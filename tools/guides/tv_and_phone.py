"""The guides of a television that ask for a phone on the way. Each screen is filmed on its own, both on one clock, and the
film is cut from one to the other (cut.py).

  python tv_and_phone.py <apk> [en|ru] [guide ...]     after tv_alone.py and record.py: both start from the states these left
  python tv_and_phone.py --take [en|ru] [guide ...]    only makes the takes again from what is recorded

Both emulators of emulator.sh are running. GUIDE_APP and GUIDE_WORK as for the phone.
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys

from compose import take
from cut import cut
from device import Device, end
from recorder import Recorder, with_words_of
from scenes import NORTH, OFFICE, OWN, PASTE, SERVER, SOUTH, TAP, TO_PROVIDER, WEST
from tv import NAMES, Pair, Television, code_of, invitation, move_in
from tv_alone import DONE, TOP_BUTTON, connected
from words import LANGUAGES

work = pathlib.Path(os.environ['GUIDE_WORK'])
LIST = 'servers.txt'
# What the app names nowhere: the last tile, Add under the list, two choices of the log's level.
PLUS, ADD, OFF, INFO = (1733, 144), (1296, 965), (355, 274), (674, 274)
CODE = dict(en='The address and the code', ru='Адрес и код')
LINE = dict(en='The line and its time', ru='Строка и её время')

GUIDES = {}


def guide(before):
    def keep(steps):
        GUIDES[steps.__name__.replace('_', '-')] = (before, steps)
        return steps
    return keep


def type_in(phone, pair):
    """The television's address and code, typed into the phone's form."""
    where, code = pair.join()
    phone.find('deviceLink.address')
    phone.rest(3)
    phone.tap('deviceLink.address', TAP)
    phone.fill(where)
    phone.rest(2)
    phone.tap('deviceLink.code', TAP)
    phone.fill(code)
    phone.rest(2)
    phone.tap('deviceLink.connect', TAP, rest=2, closes_keyboard=True)


def own_servers_before(tv, phone):
    """A file with two links on the television, a third server on the phone."""
    phone.device.copy_own('west', phone.language)
    phone.press('accessibility.add', rest=4)
    phone.press(PASTE, rest=2)
    phone.press('common.add', rest=6)
    file = tv.device.work / LIST
    file.write_text('\n'.join(phone.device.own(phone.language)['list'].splitlines()[:2]), 'utf8')
    tv.device.shell('rm -f /sdcard/*.xml /sdcard/Download/*')
    tv.device.adb('push', str(file), f'/sdcard/Download/{LIST}')


@guide(own_servers_before)
def own_servers_tv(pair):
    tv, phone = pair.tv, pair.phone
    tv.begin()
    tv.go('RIGHT', 'RIGHT', 'RIGHT')
    tv.ok('accessibility.add', place=PLUS)
    tv.go('DOWN')
    tv.ok('addConfig.tvImportFromFile')
    tv.find(LIST, system=True)
    tv.rest(3)
    tv.go('DOWN')
    tv.ok(LIST, system=True)
    tv.find('addConfig.title')
    tv.ok('common.add', place=ADD, rest=2)
    tv.rest(6)
    tv.go('LEFT', 'LEFT')
    tv.stand(OWN, rest=1.5)
    tv.go('DOWN', 'DOWN')
    tv.ok(NORTH, held=True)
    tv.ok('home.rename')
    tv.rest(3)
    tv.device.replace_text(OFFICE[tv.language])
    tv.rest(3)
    tv.device.press_key('BACK')
    tv.rest(3)
    tv.ok('common.save')
    tv.rest(2)
    tv.ok(OFFICE, held=True, rest=1.5)
    tv.go('DOWN')
    tv.ok('serverSelection.serverMenu.editConfig')
    tv.read(CODE, seconds=5)
    # One recording of an emulator is three minutes at most.
    tv.go_at(1)
    tv.keep_film()
    phone.begin()
    phone.tap('serverSelection.auto.title', SERVER)
    phone.tap(OWN, TO_PROVIDER)
    phone.tap(WEST, TAP, menu=True, rest=1.5)
    phone.tap('deviceLink.sendToTv', TAP)
    type_in(phone, pair)
    phone.tap('deviceLink.send', TAP, rest=2)
    phone.rest(4)
    phone.go_at(1)
    phone.keep_film()
    tv = pair.later
    tv.begin()
    tv.ok('common.save', place=TOP_BUTTON, rest=2)
    tv.rest(4)
    tv.go('DOWN')
    tv.ok(SOUTH, held=True)
    tv.go('DOWN', 'DOWN', 'DOWN')
    tv.ok('home.delete')
    tv.go('RIGHT')
    tv.ok('home.delete', rest=1.5)
    tv.end(DONE, shot=None)


def logs_before(tv, phone):
    connected(tv)
    tv.device.quiet_others()
    phone.press('navigation.settings')
    phone.scroll_to('deviceLink.receiveFromTv')
    phone.rest(1)


@guide(logs_before)
def logs_tv(pair):
    tv, phone = pair.tv, pair.phone
    tv.begin()
    tv.go('UP', 'RIGHT')
    tv.ok('navigation.info')
    tv.ok('logs.title', rest=1.5)
    tv.go('RIGHT', 'RIGHT')
    tv.stand('logs.levels.info', place=INFO)
    tv.device.fail_once()
    tv.rest(2)
    tv.go('LEFT', 'LEFT')
    tv.stand('logs.levels.off', rest=2, place=OFF)
    tv.go('DOWN')
    tv.read(LINE)
    tv.go('UP', 'UP')
    tv.read(LINE)
    tv.climb()
    tv.go('RIGHT')
    tv.ok('deviceLink.send', place=TOP_BUTTON)
    tv.ok('shareSheet.hideAppNames', rest=1.5)
    tv.rest(2)
    tv.go_at(1)
    tv.keep_film()
    phone.begin()
    phone.tap('deviceLink.receiveFromTv', TAP)
    type_in(phone, pair)
    phone.find('serverSelection.share')
    phone.look(dict(en='What the TV sent', ru='Что прислал телевизор'), seconds=5, stands=2.5)
    phone.tap('serverSelection.share', TAP)
    phone.rest(3)
    phone.end(dict(en='Pick the app', ru='Выберите приложение'), shot=None)


def record(tv, phone, name, language):
    folder = work / language / name
    if folder.exists():
        shutil.rmtree(folder)
    phone.bring_data(f'added.{language}')
    tv.bring_data(f'home.{language}')
    move_in(tv)
    for device, called in zip((tv, phone), NAMES):
        device.shell(f"settings put global device_name '{called}'")
        device.start_app()
    marks = []
    on_tv = Recorder(tv, language, folder, 'tv', tv.clock_ahead(), marks)
    on_phone = Recorder(phone, language, folder, 'phone', phone.clock_ahead(), marks)
    print(f'== {name} {language}', flush=True)

    def join():
        address, port, code = code_of(tv)
        invitation(tv, phone)
        return f'{address}:{port}', f'{code[:3]}-{code[3:]}'

    before, steps = GUIDES[name]
    before(on_tv, on_phone)
    pair = Pair(on_tv, on_phone, join)
    pair.later = Recorder(tv, language, folder, 'later', on_tv.ahead, marks)
    try:
        steps(pair)
    finally:
        on_tv.stop()
        on_phone.stop()


def make_take(name, language):
    folder = work / language / name
    marks = json.loads((folder / 'marks.json').read_text('utf8'))
    def alone(rehearsal):
        pair = Pair(rehearsal, rehearsal, lambda: ('', ''))
        pair.later = rehearsal
        GUIDES[name][1](pair)
    take(folder, with_words_of(alone, marks, language), work.parent / 'takes', name, language)
    cut(work.parent / 'takes', name, language)


def main():
    first, *arguments = sys.argv[1:]
    names = [a for a in arguments if a in GUIDES] or list(GUIDES)
    failed = []
    for language in [a for a in arguments if a in LANGUAGES] or LANGUAGES:
        if first == '--take':
            for name in names:
                make_take(name, language)
            continue
        provider = subprocess.Popen(
            [sys.executable, pathlib.Path(__file__).parent / 'provider.py', work, language],
            stdout=open(work / 'provider.log', 'w'), stderr=subprocess.STDOUT)
        try:
            phone = Device('emulator-5590', 420, 28542, work)
            tv = Television('emulator-5586', 320, 28544, work)
            for device in (phone, tv):
                device.use_language(language)
                device.prepare(work / 'ca.pem')
                device.install(first)
            phone.round_corners()
            for name in names:
                try:
                    record(tv, phone, name, language)
                    make_take(name, language)
                except Exception as error:
                    failed.append(f'{name} {language}: {error}')
                    print(failed[-1], flush=True)
                    for device in (tv, phone):
                        device.screenshot(work / f'failed.{name}.{device.kind}.{language}.png')
        finally:
            end(provider)
    if failed:
        raise SystemExit('Not recorded:\n' + '\n'.join(failed))


if __name__ == '__main__':
    main()
