"""Records the phone guides and exports clean takes with press times.

  python record.py <apk> [en|ru] [guide ...]     everything when no language or guide is named
  python record.py --take [en|ru] [guide ...]    only makes the takes again from what is recorded

A recording is kept in the work folder, and a take is made from it into GUIDE_WORK/../takes: the screen alone at its own
speed, with a list of its presses.

GUIDE_APP names the app's checkout, GUIDE_WORK the work folder; the phone emulator of emulator.sh is running.
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys

from compose import take
from device import Device, end
from recorder import Recorder, with_words_of
from scenes import GUIDES
from words import LANGUAGES

work = pathlib.Path(os.environ['GUIDE_WORK'])
here = pathlib.Path(__file__).parent


def make_take(folder, name, language):
    marks = json.loads((folder / 'marks.json').read_text('utf8'))
    take(folder, with_words_of(GUIDES[name][0], marks, language), work.parent / 'takes', name, language)


def record(device, name, language):
    steps, state = GUIDES[name]
    folder = work / language / name
    if folder.exists():
        shutil.rmtree(folder)
    kept = f'{state}.{language}'
    if state is None:
        device.forget_everything()
        device.start_app()
    else:
        if not device.has_data(kept):
            raise SystemExit(f'Record «connect» in {language} first: it leaves the state «{state}»')
        device.bring_data(kept)
        device.start_app()
    recorder = Recorder(device, language, folder)
    print(f'== {name} {language}', flush=True)
    try:
        steps(recorder)
    finally:
        recorder.stop()
    if name == 'connect':
        leave_added(recorder)


def leave_added(recorder):
    """What every other guide starts from: the subscription in, the permissions asked, nothing connected."""
    recorder.device.allow_notifications()
    recorder.press('connect.disconnect', rest=3)
    recorder.find('connect.connect')
    recorder.device.keep_data(f'added.{recorder.language}')


def main():
    arguments = sys.argv[1:]
    first = arguments.pop(0)
    languages = [a for a in arguments if a in LANGUAGES] or LANGUAGES
    names = [a for a in arguments if a in GUIDES] or list(GUIDES)
    if first == '--take':
        for language in languages:
            for name in names:
                make_take(work / language / name, name, language)
        return
    device = Device('emulator-5590', 420, 28542, work)
    failed = []
    for language in languages:
        provider = subprocess.Popen(
            [sys.executable, here / 'provider.py', work, language], stdout=open(work / 'provider.log', 'w'),
            stderr=subprocess.STDOUT)
        try:
            device.wait('the provider', lambda: 'ready' in (work / 'provider.log').read_text('utf8'))
            device.prepare(work / 'ca.pem')
            device.use_language(language)
            device.round_corners()
            device.install(first)
            for name in names:
                try:
                    record(device, name, language)
                    make_take(work / language / name, name, language)
                except Exception as error:
                    failed.append(f'{name} {language}: {error}')
                    print(failed[-1], flush=True)
                    if (work / 'failed.png').exists():
                        shutil.move(work / 'failed.png', work / f'failed.{name}.{language}.png')
        finally:
            end(provider)
    if failed:
        raise SystemExit('Not recorded:\n' + '\n'.join(failed))


main()
