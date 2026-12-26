"""Import a clean take and its action times. Run before mkdocs, never in the browser."""
import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
GUIDES = ROOT / 'docs/guides'
MEDIA = GUIDES / 'media'
CUES = ROOT / 'hooks/films'
WAITING = Path(__file__).with_name('waiting.txt')
LANGUAGES = ('en', 'ru')


def ffmpeg(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)


def encode(source, name, language, take, dest):
    screens = take['screens']
    (device,) = screens
    width, height = screens[device]
    filename = '.'.join(part for part in (name, device, language, 'mp4') if part)
    size = 720 if width < height else 1280 if width / height > 1.5 else 960
    args = ['-i', source / filename, '-vf', f'scale={size}:-2:flags=lanczos']
    ffmpeg(*args, '-an', '-c:v', 'libx264', '-threads', '4', '-preset', 'veryfast',
           '-crf', '23', '-pix_fmt', 'yuv420p', '-g', str(take['rate']), '-movflags', '+faststart', dest)


def page_of(name, language):
    page = name.removesuffix('-windows').removesuffix('-tv')
    return GUIDES / (page + ('.ru' if language == 'ru' else '') + '.md')


def marker(name):
    return rf'<!-- film {re.escape(name)} ([0-9 ]+?)(?: pending)? -->'


def publish(source, name, language, cached=False, demo=False):
    raw = source / f'{name}.{language}.json'
    movie = MEDIA / f'{name}.{language}.mp4'
    paired = name in ('tv', 'tv-windows')
    if paired:
        from pair import render, prepare
        if cached:
            prior = json.loads((CUES / raw.name).read_text('utf8'))
            if not prior.get('pair') or prior.get('preview') != demo:
                raise ValueError('Render both themes again when replacing a stand-in')
        take = (prepare(source, name, language, demo)['take'] if cached
                else render(source, name, language, movie, demo))
    else:
        take = json.loads(raw.read_text('utf8'))
        if not cached or not movie.exists():
            encode(source, name, language, take, movie)
    match = re.search(marker(name), page_of(name, language).read_text('utf8'))
    if not match:
        raise ValueError(f'No chapter markers for {name} in {language}')
    starts = list(map(int, match[1].split()))
    if starts != sorted(set(starts)) or starts[0] != 0 or starts[-1] >= len(take['steps']):
        raise ValueError(f'Check chapter starts against {raw.name}')
    steps = take['steps']
    dimensions = list(take['screens'].values())
    width, height = dimensions[0] if len(dimensions) == 1 else (1000, 900)
    chapters = []
    for i, start in enumerate(starts):
        group = steps[start:starts[i+1] if i+1 < len(starts) else None]
        first = group[0]
        target = next((s for s in group if s['press'] is not None and s['screen'] == first['screen']),first)
        when = min(target['start'] + (.24 if target['press'] is not None else .65), target['end']-.05)
        still = MEDIA / f'{name}-{i}.{language}.webp'
        if paired:
            # A chapter picture shows the settled composition, including Home on the last hold.
            when = (take['length'] - .65 if i == len(starts)-1 else
                    (steps[2]['start'] - 1 if name == 'tv' and i == 1 else
                     min(group[-1]['end']-.18, (target['press'] or first['start']+1)-.26)))
            ffmpeg('-ss', str(when), '-i', movie.with_name(f'{name}.light.{language}.mp4'), '-frames:v', '1',
                   '-vf', 'scale=900:-2', '-quality', '84', MEDIA / f'{name}-{i}.light.{language}.webp')
        ffmpeg('-ss', str(when), '-i', movie, '-frames:v','1','-vf',
               'scale=540:-2' if width < height else 'scale=900:-2','-quality','84',still)
        chapter = dict(at=first['start'] if i else 0, start=start,
                       cues=[[s['start'],s['end'],s['control']] for s in group if s['control']])
        if not paired and target['kind'] == 'tap' and target['x'] is not None:
            w,h = take['screens'][target['screen']]
            scale = min(width/w, height/h)
            chapter['point'] = [round(50+100*(p/size-.5)*size*scale/total,2)
                                for p,size,total in [(target['x'],w,width),(target['y'],h,height)]]
        chapters.append(chapter)
    CUES.mkdir(exist_ok=True)
    data = dict(length=take['length'],width=width,height=height,chapters=chapters)
    if paired:
        data['pair'] = True
        data['preview'] = demo
    (CUES / raw.name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n','utf8')
    # A take with fewer chapters than the one before leaves that one's last pictures behind.
    for old in MEDIA.glob(f'{name}-*.{language}.webp'):
        number = old.name.removeprefix(f'{name}-').split('.')[0]
        if number.isdigit() and int(number) >= len(starts):
            old.unlink()
    if not demo:
        no_longer_awaited(name, language)


def no_longer_awaited(name, language):
    """Takes the film off the list, and `pending` off its pages once no language of it is awaited."""
    entries = WAITING.read_text('utf8').splitlines()
    left = [entry for entry in entries if entry.removeprefix('retake:') != f'{name}.{language}']
    if left != entries:
        WAITING.write_text('\n'.join(left) + '\n', 'utf8')
    if any(entry.removeprefix('retake:') == f'{name}.{other}' for entry in left for other in LANGUAGES):
        return
    for other in LANGUAGES:
        page = page_of(name, other)
        text = page.read_text('utf8')
        shown = re.sub(marker(name), rf'<!-- film {name} \1 -->', text)
        if shown != text:
            page.write_text(shown, 'utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('takes', nargs='*', help='stems such as connect.ru or dns-tv.en')
    parser.add_argument('--reuse-video', action='store_true', help='Only the chapter boundaries changed')
    parser.add_argument('--pair-preview', action='store_true', help='Use the incomplete transfer takes')
    args = parser.parse_args()
    for stem in args.takes or sorted(p.stem for p in args.source.glob('*.json') if not p.stem.endswith('.pair')):
        print(stem,flush=True)
        publish(args.source,*stem.rsplit('.',1),args.reuse_video,args.pair_preview)
