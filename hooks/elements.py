"""Puts pictures of the app's controls under the sentences that name them, wherever a guide is told in words.

steps.json says by hand which controls stand at which step, one list for both languages. A guide's tab goes by the name
of its film, or by the name its film would have: connect, connect-windows, connect-tv. elements.json, written by
tools/guides/draw_elements.py, says what each control is called and how large it is.

A step's list follows the order of its words, or of the screen where the two languages name two controls the other way round:
  start.paste            the control whose name the step has in bold, in italics or as code
  phone/send.connect     the same, on another device than the tab's own
  ~add.address           a control the text does not name; it goes with the sentence of the one after it
  @film                  the step names what is on a screen of the system's; the film shows it, and nothing else does
  -Action / Действие     the step has this in bold and needs no picture of it
"""
from html import escape
import json
from pathlib import Path
import re

HERE = Path(__file__).parent
DEVICES = ('phone', 'windows', 'tv')
SCHEMES = ('dark', 'light')
# The part of its size the page draws a control at, as .control in elements.css has it.
DRAWN = .74
STEPS = json.loads((HERE / 'steps.json').read_text('utf8'))
KNOWN = json.loads((HERE / 'elements.json').read_text('utf8'))
# What a picture says that the word beside it does not.
SAID = {
    'phone/nav.settings': ('Gear in the bar at the bottom', 'Шестерёнка в нижней панели'),
    'windows/nav.settings': ('Gear on the left edge of the window', 'Шестерёнка у левого края окна'),
    'phone/home.connect': ('The large dog in goggles', 'Большая собака в очках'),
    'windows/home.connect': ('The large dog in goggles', 'Большая собака в очках'),
}
WORDS = re.compile('<p>(.*?)</p>', re.S)
SENTENCE = re.compile(r'[.!?](?:</\w+>)*\s+(?=[A-ZА-ЯЁ<«])')


def device_of(tab):
    return 'tv' if tab == 'tv' or tab.endswith('-tv') else 'windows' if tab.endswith('-windows') else 'phone'


def control(entry, tab):
    """The device and the name of an entry's control, and whether the text names it."""
    device, _, name = entry.lstrip('~').rpartition('/')
    return device or device_of(tab), name, not entry.startswith('~')


def drawn(device, name, language, told):
    width, height = told['size']
    said = SAID.get(f'{device}/{name}')
    voice = f'role="img" aria-label="{escape(said[language == "ru"])}"' if said else 'aria-hidden="true"'
    source = f'../media/elements/{device}-{name.replace(".", "-")}'
    looks = ''.join(f'<span class="on-{scheme}"><span style="background-image:url({source}-{scheme}.webp)"></span></span>'
                    for scheme in SCHEMES)
    ring = ''
    if 'part' in told:
        x, y, w, h = told['part']
        ring = (f'<span class="ring" style="left:{100*x/width:.2f}%;top:{100*y/height:.2f}%;'
                f'width:{100*w/width:.2f}%;height:{100*h/height:.2f}%"></span>')
    corner = f';border-radius:{told["corner"]*DRAWN:g}px' if 'corner' in told else ''
    return (f'<span class="control {told["shape"]}" style="--w:{width:g};--h:{height:g}{corner}" {voice}>'
            f'{looks}{ring}</span>')


def pieces(placed, language, film):
    """The controls of one sentence, those of one screen on one piece of the device."""
    out, screen = [], None
    for _, entry, found in placed:
        if entry == '@film':
            if film:
                out.append('<button type="button" class="in-film" hidden data-search-exclude="true">'
                           + ('Показать в видео' if language == 'ru' else 'Show in video') + '</button>')
            screen = None
            continue
        device, name, told = found
        # What stands at the head of a window begins a piece of its own, or its title bar would be further down.
        if screen != (device, name.split('.')[0]) or told.get('end') == 'head':
            screen = device, name.split('.')[0]
            out.append((device, set(), []))
        out[-1][1].update({told['end']} if 'end' in told else (), {'wide'} if told['size'][0] > 400 else ())
        out[-1][2].append(drawn(device, name, language, told))
    return ''.join(one if isinstance(one, str) else
                   f'<span class="piece {" ".join([one[0], *sorted(one[1])])}"><span class="screen">{"".join(one[2])}</span></span>'
                   for one in out)


def place(text, tab, step, language):
    """Where in [text] each entry of the step stands."""
    placed, waiting, at, system = [], [], 0, False
    for entry in STEPS[tab][step]:
        if entry == '@film':
            system = True
        elif not entry.startswith('-'):
            device, name, named = control(entry, tab)
            told = KNOWN.get(device, {}).get(name, {}).get(language)
            if not told:
                raise ValueError(f'{tab}, step {step+1}: {device}/{name} is not drawn, run tools/guides/draw_elements.py')
            waiting.append((entry, (device, name, told)))
            if not named:
                continue
            word = re.escape(escape(told['word'], quote=False))
            taken = {start for start, *_ in placed}
            matches = [match for match in re.finditer(rf'<(strong|em|code)[^>]*>{word}</\1>', text)
                       if match.start() not in taken]
            if not matches:
                raise ValueError(f'{tab}.{language}, step {step+1}: «{told["word"]}» of {device}/{name} is not in the text')
            # A language may name two controls the other way round: the list's order is the screen's then.
            match = next((match for match in matches if match.start() >= at), matches[0])
            placed += [(match.start(), *one) for one in waiting]
            waiting, at = [], max(at, match.end())
    placed += [(at-1 if at else WORDS.search(text).start(1), *one) for one in waiting]
    if system:
        # After the last name that is none of the app's.
        ours = {start for start, *_ in placed}
        others = [match.start() for match in re.finditer('<strong', text) if match.start() not in ours]
        if not others:
            raise ValueError(f'{tab}.{language}, step {step+1}: @film, and every name in the text is the app\'s')
        placed.append((others[-1], '@film', None))
        placed.sort(key=lambda one: one[0])
    return placed


def tell(section, tab, step, language, film=True):
    """The step with the controls it names under each sentence. [film] says whether the page has the tab's film."""
    if tab not in STEPS:
        return section
    if step >= len(STEPS[tab]):
        raise ValueError(f'{tab}.{language} has more steps than the {len(STEPS[tab])} in steps.json')
    if not STEPS[tab][step]:
        return section
    own = re.split('<details|</div>', section, maxsplit=1)[0]
    placed = place(own, tab, step, language)

    def told(match):
        text, first = match[1], match.start(1)
        out, here, start = '', 0, 0
        for end in [found.end() for found in SENTENCE.finditer(text)] + [len(text)]:
            mine = [one for one in placed if first+start <= one[0] < first+end]
            start = end
            if not mine and end < len(text):
                continue
            seen = pieces(mine, language, film)
            out += (f'<span class="do"><span>{text[here:end]}</span>'
                    + (f'<span class="seen">{seen}</span>' if seen else '') + '</span>')
            here = end
        return f'<p>{out}</p>' if 'class="seen"' in out else match[0]

    return WORDS.sub(told, own) + section[len(own):]


def steps_of(html):
    """A group's headings, each with what follows it."""
    return [part for part in re.split(r'(?=<h3[ >])', html.strip()) if part]


def tell_group(html, tab, language):
    """A group that has no film on the page."""
    return ''.join(tell(section, tab, i, language, film=False) for i, section in enumerate(steps_of(html)))


def tell_tabs(html, slug, language):
    """A guide that has no films at all: its tabs are named as their films would be."""
    names = {'Android': slug, 'Windows': f'{slug}-windows', 'Android TV': f'{slug}-tv'}
    if not STEPS.keys() & set(names.values()):
        return html
    start, *blocks = html.split('<div class="tabbed-block">')
    labels = re.findall(r'<label for="[^"]*">(.*?)</label>', start)
    for i, (label, block) in enumerate(zip(labels, blocks)):
        lead, *steps = re.split(r'(?=<h3[ >])', block)
        blocks[i] = lead + ''.join(tell(step, names.get(label), n, language, film=False) for n, step in enumerate(steps))
    return '<div class="tabbed-block">'.join([start, *blocks])
