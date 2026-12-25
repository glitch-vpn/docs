"""The guides walked with a television's remote alone.

  python tv_alone.py <apk> [en|ru] [guide ...]      everything when no language or guide is named
  python tv_alone.py --take [en|ru] [guide ...]     only makes the takes again from what is recorded

The television of emulator.sh is running on the port of GUIDE_PORT, 5586 without it. GUIDE_APP and GUIDE_WORK as for the
phone. An arrow is no step: it is seen on the way to one. A section of Settings opens as the focus comes to it.
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

from compose import take
from device import end
from recorder import Recorder, with_words_of
from scenes import GEO, GERMANY, LINK, PROVIDER
from tv import Television, move_in
from words import LANGUAGES

work = pathlib.Path(os.environ['GUIDE_WORK'])
DONE = dict(en='Done', ru='Готово')
# What the app names nowhere: the provider's tile on the shelf, the button at the top right, Home's own.
TILE, TOP_BUTTON = (1446, 124), (1720, 124)
POWER = (400, 555)
OK = dict(en='OK', ru='ОК')

GUIDES = {}


def guide(steps):
    GUIDES[steps.__name__.replace('_', '-') + '-tv'] = steps
    return steps


def connected(r):
    r.device.press_key('DPAD_CENTER')
    r.find(dict(en='Connected', ru='Подключено'))
    r.rest(5)


def open_section(r, section, down):
    r.go('UP', 'RIGHT', 'RIGHT')
    r.ok('navigation.settings')
    r.go(*['DOWN'] * down)
    r.stand(section)


@guide
def connect(r):
    """From Home as the first subscription leaves it, with Android's question unanswered."""
    r.device.forget_everything()
    r.device.start_app()
    add_subscription(r)
    # An emulator awaits a finger until its first arrow, and a real television never does.
    for arrow in 'DPAD_UP', 'DPAD_DOWN':
        r.device.press_key(arrow)
        r.rest(1)
    r.begin()
    r.ok('', place=POWER, rest=1.5)
    r.ok('common.continue', rest=1.5)
    r.find(OK, system=True)
    # A key pressed while the question is still coming up is lost.
    r.rest(4)
    for _ in range(3):
        r.go('DOWN', 'LEFT')
        if r.device.has_focus(OK[r.language]):
            break
    r.ok(OK, system=True, rest=1.5)
    r.find(dict(en='Connected', ru='Подключено'))
    r.rest(3)
    r.end(DONE, shot=None)


@guide
def block_ads(r):
    connected(r)
    r.begin()
    open_section(r, 'settings.routing.title', 2)
    r.go('RIGHT', 'DOWN')
    r.ok('settings.routing.adsPreset')
    r.rest(GEO)
    r.ok('settings.routing.reconnect')
    r.rest(5)
    r.end(DONE, shot=None)


@guide
def change_server(r):
    connected(r)
    r.begin()
    r.go('RIGHT', 'RIGHT')
    r.stand(PROVIDER, rest=1.2)
    r.go('DOWN', 'DOWN')
    r.ok(GERMANY)
    r.rest(4)
    r.end(DONE, shot=None)


@guide
def keep_connected(r):
    r.begin()
    open_section(r, 'settings.connectionSection', 1)
    r.go('RIGHT')
    r.ok('settings.connectOnLaunch')
    r.go('DOWN')
    r.ok('settings.autostart.title')
    r.end(DONE, shot=None)


@guide
def not_working(r):
    r.begin()
    open_section(r, 'settings.aboutSection', 4)
    r.go('RIGHT', 'DOWN')
    r.ok('settings.about.collectDiagnostics')
    r.find('diagnostics.title')
    r.rest(2)
    r.go('DOWN', 'DOWN')
    r.ok('diagnostics.run', place=(1080, 503))
    r.find(dict(en='4 of 4 servers answering', ru='Доступно 4 из 4 серверов'), seconds=60)
    r.ok('deviceLink.send', place=TOP_BUTTON, rest=1.5)
    r.end(DONE, shot=None)


@guide
def subscriptions(r):
    r.begin()
    r.go('RIGHT', 'RIGHT')
    r.ok(PROVIDER, place=TILE, held=True)
    r.ok('serverSelection.details')
    r.ok('serverSelection.update')
    r.rest(4)
    r.back(rest=1.2)
    r.ok(PROVIDER, place=TILE, held=True)
    r.go('DOWN')
    r.ok('home.delete')
    r.go('RIGHT')
    r.ok('home.delete', rest=1.2)
    r.end(DONE, shot=None)


def tick_chrome(r):
    r.find('Chrome')
    r.rest(2)
    # In English Calendar and Camera stand before it; in Russian they have Russian names, which come after.
    r.go(*['DOWN'] * dict(en=2, ru=0)[r.language])
    r.ok('Chrome')
    r.back()


@guide
def bypass(r):
    r.begin()
    open_section(r, 'settings.routing.title', 2)
    r.go('RIGHT', 'DOWN', 'DOWN')
    r.ok('settings.routing.splitTunneling')
    tick_chrome(r)
    r.end(DONE, shot=None)


@guide
def only_selected(r):
    r.begin()
    open_section(r, 'settings.routing.title', 2)
    r.go('RIGHT')
    r.ok('settings.routing.mode.title')
    r.go('DOWN')
    r.ok('settings.routing.mode.direct')
    r.rest(1)
    r.go('DOWN', 'DOWN')
    r.ok('settings.routing.splitTunneling')
    tick_chrome(r)
    r.end(DONE, shot=None)


@guide
def dns(r):
    r.begin()
    open_section(r, 'settings.routing.title', 2)
    r.go('RIGHT', 'DOWN', 'DOWN', 'DOWN')
    r.ok('settings.routing.dnsServer.title')
    # Provider cannot be chosen, and the focus passes it.
    r.go('DOWN', 'DOWN', 'DOWN')
    r.ok('AdGuard')
    r.end(DONE, shot=None)


def add_subscription(r):
    """The first run, ended by the provider's button on a site."""
    r.device.shell(f"am start -a android.intent.action.VIEW -d 'glitch://add/{LINK}'")
    r.find('addConfig.title')
    r.rest(2)
    r.device.press_key('DPAD_CENTER')
    r.find('addConfig.addedTitle')
    r.rest(2)
    r.device.press_key('DPAD_CENTER')
    r.find(dict(en='Not connected', ru='Не подключено'))
    r.rest(8)


def leave_home(tv, language):
    """What every guide here starts from: the subscription in, nothing connected, the pings of its servers done."""
    r = Recorder(tv, language, work / language)
    tv.forget_everything()
    tv.start_app()
    add_subscription(r)
    tv.keep_data(f'home.{language}')


def record(tv, name, language):
    folder = work / language / name
    if folder.exists():
        shutil.rmtree(folder)
    tv.bring_data(f'home.{language}')
    move_in(tv)
    tv.start_app()
    r = Recorder(tv, language, folder)
    print(f'== {name} {language}', flush=True)
    try:
        GUIDES[name](r)
    finally:
        r.stop()


def make_take(name, language):
    folder = work / language / name
    marks = json.loads((folder / 'marks.json').read_text('utf8'))
    take(folder, with_words_of(GUIDES[name], marks, language), work.parent / 'takes', name, language)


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
            tv = Television(f"emulator-{os.environ.get('GUIDE_PORT', 5586)}", 320, 28544, work)
            tv.wait('the provider', lambda: 'ready' in (work / 'provider.log').read_text('utf8'))
            tv.adb('root', check=False)
            time.sleep(3)
            tv.adb('wait-for-device')
            tv.use_language(language)
            tv.prepare(work / 'ca.pem')
            tv.install(first)
            leave_home(tv, language)
            for name in names:
                try:
                    record(tv, name, language)
                    make_take(name, language)
                except Exception as error:
                    failed.append(f'{name} {language}: {error}')
                    print(failed[-1], flush=True)
                    if (work / 'failed.png').exists():
                        shutil.move(work / 'failed.png', work / f'failed.{name}.{language}.png')
        finally:
            end(provider)
    if failed:
        raise SystemExit('Not recorded:\n' + '\n'.join(failed))


if __name__ == '__main__':
    main()
