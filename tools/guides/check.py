"""Check labels, chapter boundaries and local media. GUIDE_APP names the app checkout."""
import json
import pathlib
import re
import sys

from words import LANGUAGES, translations

GUIDES = pathlib.Path(__file__).parents[2] / 'docs/guides'
CUES = GUIDES.parents[1] / 'hooks/films'
sys.path.append(str(CUES.parent))
from elements import DEVICES, KNOWN, SCHEMES, STEPS, control  # noqa: E402

WAITING = pathlib.Path(__file__).with_name('waiting.txt')
# Words of Android, Windows and the browser, and the names the app does not translate.
OTHERS = {
    'en': {'Allow', 'OK', 'Always-on VPN', 'Block connections without VPN', 'Turn on', '+', '⋮', '×', 'Yes', 'AdGuard',
           'Quad9', 'Add 1', 'Add 2'},
    'ru': {'Разрешить', 'ОК', 'Постоянная VPN', 'Блокировать соединения без VPN', 'Включить', '+', '⋮', '×', 'Да',
           'AdGuard', 'Quad9', 'Добавить 1', 'Добавить 2'},
}
HEADINGS = {'en': {'Getting started', 'Your own setup', 'Advanced'}, 'ru': {'Начало', 'Настройка под себя', 'Для опытных'}}


def shown(value):
    if isinstance(value, dict):
        for part in value.values():
            yield from shown(part)
    else:
        yield value



def blocks(text, written):
    """Check each platform, including sender tabs nested under TV."""
    tab = re.compile(r'^( *)=== "([^"]+)" *$', re.M)
    tabs = list(tab.finditer(text))
    count = 0 if written else len(tabs)
    if text.count('<!-- film ') != count or text.count('<!-- /film -->') != count:
        raise ValueError('expected one film and written steps per tab')
    for i, header in enumerate(tabs):
        level = len(header[1])
        end = next((t.start() for t in tabs[i+1:] if len(t[1]) <= level), len(text))
        body = text[header.end():end]
        if written:
            if level or header[2] not in ('Android', 'Windows', 'Android TV'):
                raise ValueError(f'unrecognised text tab {header[2]}')
            if not re.search(r'^    [^#< ?\n]', body.split('\n\n## ', 1)[0], re.M):
                raise ValueError(f'{header[2]} needs written steps')
            yield header[2], None
            continue
        own = list(re.finditer(r'^' + ' '*(level+4) + r'<!-- film ([-a-z0-9]+) ([0-9 ]+?)( pending)? -->\n'
                               r'(.*?)^' + ' '*(level+4) + r'<!-- /film -->', body, re.M | re.S))
        if len(own) != 1:
            raise ValueError(f'{header[2]} needs its own film and written steps')
        yield header[2], own[0].groups()


def media_errors(page, text, language, waiting, used, written):
    names = re.findall(r'\]\(media/([a-z0-9.-]+)\.webp\)', text)
    slug = page.name.split('.')[0]
    try:
        groups = list(blocks(text, slug in written))
    except ValueError as error:
        yield str(error)
        return
    if not groups and (slug in written or slug not in {'index', 'routing'}):
        yield 'no platform tabs'
    for tab, film in groups:
        if film is None:
            continue
        name, numbers, pending, body = film
        expected = {'Android': slug, 'Windows': slug+'-windows',
                    'Android TV': ('bypass' if slug == 'bypass-app' else slug)+'-tv',
                    'From a phone': 'tv', 'С телефона': 'tv',
                    'From a computer': 'tv-windows', 'С компьютера': 'tv-windows'}
        if expected.get(tab) != name:
            yield f'{tab}: wrong film {name}'
        starts = list(map(int, numbers.split()))
        parts = re.split(r'^ +### +', body, flags=re.M)
        if (not starts or starts != sorted(set(starts)) or starts[0] != 0
                or len(parts) != len(starts)+1 or parts[0].strip()):
            yield f'{name}: check one start per heading, beginning at zero'
        for i, part in enumerate(parts[1:], 1):
            title, _, content = part.partition('\n')
            content = re.sub(r'<!--.*?-->|!\[.*?\]\(.*?\).*', '', content, flags=re.S).strip()
            if not title.strip() or not content or content.startswith(('???', '#', '===', '<')):
                yield f'{name}: missing written instruction for step {i}'
        stem = f'{name}.{language}'
        cues = CUES / f'{stem}.json'
        movie = GUIDES / 'media' / f'{stem}.mp4'
        if stem in waiting and not cues.exists() and not movie.exists():
            used.add(stem)
            continue
        if pending:
            # The page shows the steps alone, whatever the film there is does.
            if 'retake:' + stem in waiting:
                used.add('retake:' + stem)
                continue
            if not any(entry in waiting for other in LANGUAGES
                       for entry in (f'{name}.{other}', f'retake:{name}.{other}')):
                yield f'{name}: pending, and no take of it is awaited'
        if not movie.is_file() or not movie.stat().st_size:
            yield f'no {movie.name}'
        if not cues.is_file():
            yield f'no {cues.name}'
            continue
        data = json.loads(cues.read_text('utf8'))
        if 'retake:' + stem in waiting:
            used.add('retake:' + stem)
        if data.get('preview'):
            if stem not in waiting:
                yield f'{name}: stand-in needs a final take'
            used.add(stem)
        if [step['start'] for step in data['chapters']] != starts:
            yield f'{name}: reimport the chapter timings'
        if name in ('tv', 'tv-windows'):
            if not data.get('pair'):
                yield f'{name}: expected a two-screen export'
            light = GUIDES / 'media' / f'{name}.light.{language}.mp4'
            if not light.is_file() or not light.stat().st_size:
                yield f'no {light.name}'
            names.extend(f'{name}-{i}.light' for i in range(len(starts)))
        names.extend(f'{name}-{i}' for i in range(len(starts)))
    for name in names:
        picture = GUIDES / 'media' / f'{name}.{language}.webp'
        if not picture.is_file() or not picture.stat().st_size:
            yield f'no {picture.name}'


# Names a picture shows and the app does not translate: made-up ones, the core's own words and a sign.
SAMPLES = re.compile(r'example\.com|^Example VPN$|^Netherlands$|^Нидерланды$|^domain$|^⋮$'
                     r'|^192\.0\.2\.|^Russia$|^Россия$|^Chrome$|^Microsoft Edge$|^AdGuard$|^(Add|Добавить) 1$')


def told_steps(page):
    """Each tab of a guide by the name steps.json has for it, with the names each step's own words have in bold and those
    in italics or as code."""
    text = page.read_text('utf8')
    groups = re.findall(r'<!-- film ([-a-z0-9]+) [0-9 ]+?(?: pending)? -->(.*?)<!-- /film -->', text, re.S)
    if not groups:
        slug = page.name.split('.')[0]
        groups = [(slug + {'Android': '', 'Windows': '-windows', 'Android TV': '-tv'}[tab], body) for tab, body in
                  re.findall(r'^=== "(Android|Windows|Android TV)" *\n(.*?)(?=^\S|\Z)', text, re.M | re.S)]
    for tab, body in groups:
        steps = []
        for step in re.split(r'^ +### +.*\n', body, flags=re.M)[1:]:
            # A step's own words end where its questions begin.
            own = re.sub(r'\s+', ' ', re.split(r'^ +\?\?\?', step, flags=re.M)[0])
            bold = re.findall(r'\*\*(.+?)\*\*', own)
            steps.append((bold, re.findall(r'(?<!\*)\*([^*]+)\*(?!\*)|`([^`]+)`', re.sub(r'\*\*.+?\*\*', '', own))))
        yield tab, [(bold, {part for pair in rest for part in pair if part}) for bold, rest in steps]


def step_errors(tab, entries, bold, rest, language):
    """What keeps one step from showing every control it names."""
    shown_here, excused = set(), set()
    for entry in entries:
        if entry.startswith('-'):
            word = entry[1:].split(' / ')[LANGUAGES.index(language)]
            excused.add(word)
            if word not in bold:
                yield f'«{word}» is said to need no picture, and the text does not name it'
        elif entry != '@film':
            device, name, named = control(entry, tab)
            told = KNOWN.get(device, {}).get(name)
            if not told:
                yield f'{device}/{name} is not drawn, run draw_elements.py'
            elif named:
                shown_here.add(told[language]['word'])
                if told[language]['word'] not in rest.union(bold):
                    yield f'«{told[language]["word"]}» of {device}/{name} is not in the text'
    for word in dict.fromkeys(bold):
        if word in shown_here | excused or word in OTHERS[language] and '@film' in entries:
            continue
        yield (f'«{word}» is on a screen of the system\'s, and the step has no @film' if word in OTHERS[language] else
               f'«{word}» has no picture, and steps.json does not say that it needs none')


def element_errors():
    """Holds steps.json and the pictures of the app's controls against the guides' words and the app's labels."""
    found = set()
    for page in sorted(GUIDES.glob('*.md')):
        language = 'ru' if page.name.endswith('.ru.md') else 'en'
        for tab, steps in told_steps(page):
            if tab not in STEPS:
                continue
            found.add(tab)
            if len(steps) != len(STEPS[tab]):
                yield f'{page.name}: {tab} has {len(steps)} steps, steps.json has {len(STEPS[tab])}'
                continue
            for number, (entries, (bold, rest)) in enumerate(zip(STEPS[tab], steps), 1):
                for error in step_errors(tab, entries, bold, rest, language):
                    yield f'{page.name}: {tab}, step {number}: {error}'
    for tab in sorted(STEPS.keys() - found):
        yield f'steps.json: no guide has a tab {tab}'
    used = {control(entry, tab)[:2] for tab, steps in STEPS.items() for step in steps for entry in step if entry[0] not in '-@'}
    labels = {language: {text.rstrip('.') for text in shown(translations(language))} for language in LANGUAGES}
    for device, name in sorted((device, name) for device in DEVICES for name in KNOWN.get(device, {})):
        if (device, name) not in used:
            yield f'{device}/{name} is drawn and no step shows it, run draw_elements.py'
        for language in LANGUAGES:
            word = KNOWN[device][name][language]['word']
            if word not in labels[language] and not SAMPLES.search(word):
                yield f'{device}/{name}: the app no longer says «{word}», run draw_elements.py'
            for scheme in SCHEMES:
                picture = GUIDES / 'media/elements' / f'{device}-{name.replace(".", "-")}-{scheme}.{language}.webp'
                if not picture.is_file():
                    yield f'no {picture.name}'


def main():
    if '--elements' in sys.argv:
        lost = list(element_errors())
        print('\n'.join(lost) or f'Every control named in {len(STEPS)} tabs has its picture')
        sys.exit(bool(lost))
    missing = list(element_errors())
    entries = WAITING.read_text('utf8').split()
    written = {entry[5:] for entry in entries if entry.startswith('text:')}
    waiting = {entry for entry in entries if not entry.startswith('text:')}
    for slug in sorted(written):
        pair = [GUIDES / f'{slug}{suffix}.md' for suffix in ('', '.ru')]
        if not all(page.is_file() for page in pair):
            missing.append(f'{slug}: missing text guide or translation')
            continue
        en, ru = [re.findall(r'^=== "([^"]+)"', page.read_text('utf8'), re.M) for page in pair]
        if en != ru or len(en) != len(set(en)):
            missing.append(f'{slug}: mismatched or duplicate text tabs')
    used = set()
    if '--release' in sys.argv and waiting:
        missing.append(f'{len(waiting)} outstanding takes in waiting.txt')
    for language in LANGUAGES:
        known = {text.rstrip('.') for text in shown(translations(language))} | OTHERS[language] | HEADINGS[language]
        for page in sorted(GUIDES.glob('*.md')):
            if page.name.endswith('.ru.md') != (language == 'ru'):
                continue
            text = page.read_text('utf8')
            for bold in re.findall(r'\*\*(.+?)\*\*', text, re.S):
                words = re.sub(r'\s+', ' ', bold).rstrip('.')
                if words not in known:
                    missing.append(f'{page.name}: «{words}» is not in the app')
            missing.extend(f'{page.name}: {error}' for error in media_errors(page, text, language, waiting, used, written))
    for stem in sorted(waiting - used):
        missing.append(f'Remove completed or unused take {stem} from waiting.txt')
    print('\n'.join(missing) or 'Guide labels, chapter boundaries and required media passed')
    print(f'{len(written)} text guides, {len(waiting)} outstanding takes')
    sys.exit(bool(missing))


if __name__ == "__main__":
    main()
