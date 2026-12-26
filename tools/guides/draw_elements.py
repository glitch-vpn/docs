"""Draws the controls the written steps show, out of the app's own widgets, and records what each one is called.

    GUIDE_APP=<app checkout> python tools/guides/draw_elements.py [phone|windows|tv ...]

The app's test/guides/ walks its screens with made-up data and cuts each control out in both languages and both themes.
hooks/steps.json, written by hand, says which of them stands at which step: only those are kept. When a walk no longer
finds a control, or draws none a step asks for, its name is printed and nothing here is replaced.
"""
import functools
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

from PIL import Image, ImageChops

from words import LANGUAGES, app

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'hooks'))
from elements import DEVICES, KNOWN, SCHEMES, STEPS, control  # noqa: E402

MEDIA = ROOT / 'docs/guides/media/elements'
DOTS = 3
# A control taller than a few rows, as the dog on Home is, is drawn at this part of its size.
HIGH, TALL = 200, .64
# The television draws everything a quarter larger, for a reader across the room.
SCALE = {'phone': 1, 'windows': 1, 'tv': .8}
# How near the head or the foot of the screen a control stands for the page to draw that end of the device. A window's
# head is its title bar; a television is so wide that one of its ends is always in sight.
END = {'phone': 44, 'windows': 60, 'tv': 270}


def asked(devices):
    """The controls the steps show, by device."""
    found = {device: set() for device in devices}
    for name, steps in STEPS.items():
        for entry in (entry for step in steps for entry in step if entry[0] not in '-@'):
            device, which, _ = control(entry, name)
            if device in found:
                found[device].add(which)
    return found


def walk(device, folder):
    flutter = 'flutter.bat' if os.name == 'nt' else 'flutter'
    run = subprocess.run([flutter, 'test', '--concurrency=2', f'--dart-define=GUIDE_ELEMENTS={folder.as_posix()}',
                          f'test/guides/{device}_test.dart'], cwd=app(), stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, encoding='utf8', errors='replace')
    if run.returncode:
        lost = sorted(set(re.findall(rf'{device}/\S+: «.*» .*screen', run.stdout)))
        sys.exit('\n'.join(lost) or run.stdout[-6000:])


def save(image, path):
    image.save(path, 'webp', lossless=True)
    if path.stat().st_size > 16000:
        # The dog: flat colours, so a palette holds it at a third of the weight. What it stands on stays as it was.
        ground = Image.new('RGBA', image.size, image.getpixel((0, 0)))
        drawn = functools.reduce(ImageChops.lighter, ImageChops.difference(image, ground).split())
        few = image.quantize(96, method=Image.Quantize.FASTOCTREE).convert('RGBA')
        Image.composite(few, ground, drawn.point(lambda value: 255 * (value > 0))).save(path, 'webp', lossless=True)


def trim(images, facts, device):
    """The control without the empty room around it, cut alike in both themes. [shape] says what the page adds: a row of
    a list comes with square corners, a control with no edge of its own stands on a plate, and the rail keeps to the
    window's side."""
    inks = [image.getchannel('A') for image in images]
    boxes = [ink.getbbox() for ink in inks]
    left, top = (min(box[side] for box in boxes) for side in (0, 1))
    right, foot = (max(box[side] for box in boxes) for side in (2, 3))
    ink = inks[0].crop((left, top, right, foot))
    width, height = ink.size
    # The share of the width that a line at the head or the foot of it covers.
    line = max(sum(alpha > 20 for alpha in ink.crop((0, y, width, y + 1)).tobytes()) / width
               for y in (0, 1, 2, height - 3, height - 2, height - 1))
    square = min(ink.getpixel((x, y)) for x in (0, width - 1) for y in (0, height - 1)) > 250
    shape = ('flush' if facts['left'] <= 0 else 'row' if square else
             'own' if line > .5 or height > HIGH * DOTS else 'bare')
    if shape == 'bare':
        # Its room is the row it stands in.
        left, top, (right, foot) = 0, 0, images[0].size
    scale = SCALE[device]
    if (foot - top) * scale > HIGH * DOTS:
        scale = TALL
    size = round((right - left) * scale), round((foot - top) * scale)
    images = [image.crop((left, top, right, foot)) for image in images]
    if scale != 1:
        images = [image.resize(size, Image.LANCZOS) for image in images]
    told = dict(word=facts['word'], size=[round(side / DOTS, 1) for side in size], shape=shape)
    if 'headed' in facts:
        told['shape'] += ' headed'
    if 'part' in facts:
        x, y, w, h = facts['part']
        told['part'] = [round(value * scale, 1) for value in (x - left / DOTS, y - top / DOTS, w, h)]
    if 'corner' in facts:
        told['corner'] = facts['corner'] * scale
    end = 'foot' if facts['foot'] < min(facts['top'], END[device]) else 'head' if facts['top'] < END[device] else None
    return images, told | (dict(end=end) if end else {})


def gather(device, names, source, out):
    """Cuts the pictures of [names] into [out] and gives what the page has to know of them."""
    missing = [name for name in sorted(names) if not (source / f'{name}.en.dark.json').exists()]
    if missing:
        sys.exit('\n'.join(f'{device}/{name}: steps.json shows it and no walk in test/guides/ takes it' for name in missing))
    found = {}
    for name in sorted(names):
        for language in LANGUAGES:
            facts = json.loads((source / f'{name}.{language}.dark.json').read_text('utf8'))
            images, told = trim([Image.open(source / f'{name}.{language}.{scheme}.png').convert('RGBA')
                                 for scheme in SCHEMES], facts, device)
            for scheme, image in zip(SCHEMES, images):
                save(image, out / f'{device}-{name.replace(".", "-")}-{scheme}.{language}.webp')
            found.setdefault(name, {})[language] = told
    return found


def main():
    devices = sys.argv[1:] or DEVICES
    with tempfile.TemporaryDirectory() as folder:
        source, out = pathlib.Path(folder, 'app'), pathlib.Path(folder, 'site')
        out.mkdir()
        for device, names in asked(devices).items():
            walk(device, source)
            KNOWN[device] = gather(device, names, source / device, out)
        MEDIA.mkdir(parents=True, exist_ok=True)
        for device in devices:
            for old in MEDIA.glob(f'{device}-*.webp'):
                old.unlink()
        for picture in out.iterdir():
            (MEDIA / picture.name).write_bytes(picture.read_bytes())
    (ROOT / 'hooks/elements.json').write_text(
        json.dumps(KNOWN, ensure_ascii=False, indent=1, sort_keys=True) + '\n', 'utf8', newline='\n')
    pictures = list(MEDIA.glob('*.webp'))
    print(len(pictures), 'pictures', sum(picture.stat().st_size for picture in pictures) // 1024, 'KB')


if __name__ == '__main__':
    main()
