"""Verify frame mappings and encoded media for the new renderer."""
import json
from pathlib import Path
import subprocess
import re
import sys
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'hooks'))
from elements import KNOWN, STEPS, SCHEMES, control, device_of  # noqa: E402
from illustrated import BOOK  # noqa: E402

media = ROOT/'docs/guides/media/studio'


def verify(tab,lang,scheme,story):
    suffix = f'-{scheme}.{lang}'
    video = media / f'{tab}{suffix}.mp4'
    info = json.loads(subprocess.check_output([
        'ffprobe','-v','error','-of','json','-show_entries',
        'stream=codec_name,width,height,duration,pix_fmt,r_frame_rate',str(video)]))
    stream, = info['streams']
    assert stream['codec_name']=='h264' and stream['pix_fmt']=='yuv420p', video
    assert stream['r_frame_rate']=='30/1', video
    assert abs(float(stream['duration'])-story['seconds']) < .05, video
    previous = -1
    files = [video]
    serial = 0
    timeline = [frame for chapter in story["frames"] for frame in chapter]
    for chapter,entries in zip(story['frames'],STEPS[tab],strict=True):
        assert chapter and not chapter[0].get('alternative'), (tab, 'missing main shot')
        named = {control(key,tab)[:2] for key in entries if not key.startswith(('-','@'))}
        shown = {(frame.get('device',device_of(tab)), name) for frame in chapter for name in frame['controls']}
        assert named <= shown, (tab,named-shown)
        for frame in chapter:
            assert frame['id'] == serial and frame['label'], (tab,frame)
            serial += 1
            assert previous < frame['time'] < story['seconds'], video
            assert previous >= 0 or frame['time']==0, video
            if frame.get('alternative'):
                assert serial < len(timeline) and frame['time']==timeline[serial]['time'], (tab,frame)
            else:
                previous = frame['time']
            picture = media / f'{tab}-{frame["id"]}{suffix}.webp'
            with Image.open(picture) as image:
                image.load()
                wide = {'info.tablet': (2560, 1600), 'info.wide': (1770, 1095), 'all.tablet': (2560,1600), 'all.table': (1770,1095)}
                key = frame['controls'][-1] if frame['controls'] else ''
                if key in wide:
                    assert frame.get('alternative') and image.size == wide[key], picture
                elif tab == 'layouts-windows' and frame['device'] == 'windows':
                    assert (stream['width'],stream['height']) == (1770,1096),video
                    table = key.startswith('table.') or key == 'style.button' or (
                        key == 'nav.home' and any('style.table' in step['controls'] for step in chapter))
                    assert image.size == (1770 if table else 1116,1095),picture
                elif frame.get('device',device_of(tab)) == device_of(tab):
                    assert image.width==stream['width'] and stream['height']-image.height in (0,1),picture
                else:
                    assert image.size == {'phone': (720,1560), 'windows': (1116,1095), 'tv': (1440,810)}[frame['device']], picture
            files.append(picture)
    assert abs(story['seconds'] - previous - 3) < .005, video
    return files


if __name__=='__main__':
    files = set()
    for ru in (False, True):
        used = {key for guide in media.parents[1].glob('*.md') if guide.name.endswith('.ru.md')==ru
                for key in re.findall(r'<!-- film ([-a-z0-9]+) -->', guide.read_text('utf8'))}
        assert used==set(BOOK), ('ru' if ru else 'en',used^set(BOOK))
    cuts = media.parent/'elements'
    expected = {cuts/f'{device}-{name.replace(".", "-")}-{scheme}.{lang}.webp'
                for device,items in KNOWN.items() for name in items
                for scheme in SCHEMES for lang in ('en','ru')}
    assert expected == set(cuts.glob('*.webp')), expected ^ set(cuts.glob('*.webp'))
    for tab, steps in STEPS.items():
        for index, entries in enumerate(steps, 1):
            for lang in ('en', 'ru'):
                for scheme in SCHEMES:
                    seen = {}
                    for entry in entries:
                        if entry.startswith(('-', '@', '!')):
                            continue
                        device, name, _ = control(entry, tab)
                        facts = KNOWN[device][name][lang]
                        path = cuts / f'{device}-{name.replace(".", "-")}-{scheme}.{lang}.webp'
                        # Two targets on the same toolbar can have the same pixels.
                        key = device, tuple(facts.get('part', ())), path.read_bytes()
                        assert key not in seen, (tab, index, lang, scheme, seen.get(key), name)
                        seen[key] = name
    for tab in BOOK:
        shape = lambda lang: [[(f['device'],f['controls'],f.get('alternative')) for f in chapter]
                              for chapter in BOOK[tab][lang]['frames']]
        assert shape('en') == shape('ru'), tab
        for lang in ('ru','en'):
            for scheme in SCHEMES:
                files.update(verify(tab,lang,scheme,BOOK[tab][lang]))
    assert files and set(media.iterdir())==files, set(media.iterdir())-files
    print(len(BOOK),'device tabs,',len(files),'assets verified')
