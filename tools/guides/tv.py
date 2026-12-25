"""The guide with two screens: a television and a phone, each filmed on its own and put on one clock.

  python tv.py <apk> [en|ru]          after record.py: the phone starts from the state «connect» left
  python tv.py --take [en|ru]         only makes the take again from what is recorded

Both emulators of emulator.sh are running. GUIDE_APP and GUIDE_WORK as for the phone.
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time

from compose import take
from device import Device, end
from recorder import Recorder, with_words_of
from scenes import PROVIDER, TAP, TO_PROVIDER
from words import LANGUAGES

work = pathlib.Path(os.environ['GUIDE_WORK'])
# The address a home network would give the television.
TV_ADDRESS = '192.168.1.24'
# This computer's port that leads to the television: the television's own number may be taken here.
DOOR = 28545
# As devices are called: the app puts the name into a sentence, where a Russian word would need its case.
NAMES = ('Android TV', 'Pixel 6a')
# The television's buttons at the top right, wider in Russian.
ADD, DONE = dict(en=(1719, 125), ru=(1675, 125)), dict(en=(1710, 125), ru=(1703, 125))


class Television(Device):
    kind = 'tv'

    def prepare(self, authority_file):
        """Tells Android it is a television, which it reads when it starts, and gives it a home network's address."""
        self.adb('wait-for-device')
        self.wait('Android', self.booted, 600)
        self.adb('root', check=False)
        time.sleep(3)
        self.adb('wait-for-device')
        if 'leanback' not in self.shell('pm list features'):
            self.shell('''
              cp -r /system/etc/permissions /data/local/tmp/
              echo '<permissions><feature name="android.software.leanback"/><feature name="android.hardware.type.television"/></permissions>' > /data/local/tmp/permissions/television.xml
              chmod 755 /data/local/tmp/permissions; chmod 644 /data/local/tmp/permissions/*
              chcon -R u:object_r:system_file:s0 /data/local/tmp/permissions
              mount --bind /data/local/tmp/permissions /system/etc/permissions
              setprop sys.boot_completed 0; setprop ctl.restart zygote
            ''')
            time.sleep(8)
            self.wait('Android', self.booted, 300)
            time.sleep(12)
        super().prepare(authority_file)

    def has_focus(self, text):
        """Whether the remote's focus is on what says that in one of Android's own windows."""
        self.shell('uiautomator dump /data/local/tmp/view.xml', check=False)
        return re.search(f'text="{text}"[^>]*focused="true"', self.shell('cat /data/local/tmp/view.xml')) is not None

    def replace_text(self, text):
        self.ask('ext.flutter.marionette.enterText', focused='true', input=text)

    def tidy_status_bar(self):
        """It has none: every icon of this one is hidden."""
        super().tidy_status_bar()
        self.shell('settings put secure icon_blacklist clock,battery,wifi,mobile,airplane,rotate,bluetooth,volume,zen,'
                   'alarm_clock,location,vpn,cast,hotspot,managed_profile,microphone,camera')


class Pair:
    """The two recorders a guide is walked with."""

    def __init__(self, tv, phone, join=lambda: ''):
        self.tv, self.phone, self.join = tv, phone, join


def steps(pair):
    tv, phone = pair.tv, pair.phone
    tv.begin()
    phone.begin()
    tv.look(dict(en='Open Glitch on the TV', ru='Откройте Glitch на телевизоре'), seconds=4, stands=3)
    phone.look(dict(en="Point the phone's camera at the code", ru='Наведите камеру телефона на код'), seconds=4, stands=3)
    # What the camera reads off the television.
    phone.device.shell(f"am start -a android.intent.action.VIEW -d '{pair.join()}'")
    phone.find('deviceLink.connect')
    # Android may bring its keyboard up under the form late, and the button moves with it.
    phone.rest(6)
    phone.tap('deviceLink.connect', TAP, rest=2, closes_keyboard=True)
    phone.tap(PROVIDER, TO_PROVIDER, rest=2)
    phone.tap('deviceLink.send', TAP, rest=1.5)
    add_and_open_home(tv)
    phone.go_at(1)
    phone.rest(0.5)
    phone.keep_film()


def add_and_open_home(tv):
    """What came is added with the remote, and the first run ends on Home."""
    press = dict(en='Press {}', ru='Нажмите {}')
    tv.key('DPAD_CENTER', 'addConfig.submit', press, shows='addConfig.title', place=ADD[tv.language], rest=4, stands=3)
    tv.find('addConfig.addedTitle')
    tv.key('DPAD_CENTER', 'common.done', press, shows='addConfig.addedTitle', place=DONE[tv.language], rest=3, stands=2)
    tv.find(dict(en='Not connected', ru='Не подключено'))
    tv.rest(2)
    tv.end(dict(en='The servers are on the TV', ru='Серверы на телевизоре'), shot=None)


def code_of(tv):
    """The address, the port and the code under the television's QR code."""
    def shown():
        words = [element.get('text') or '' for element in tv.elements()]
        where = next((found for word in words if (found := re.fullmatch(f'({re.escape(TV_ADDRESS)}):(\\d+)', word))), None)
        code = next((word for word in words if re.fullmatch(r'[0-9A-Z]{3}[ -]?[0-9A-Z]{3}', word)), None)
        return where and code and (where[1], where[2], re.sub(r'[ -]', '', code))
    return tv.wait('the code', shown)


def open_door(tv, address, port, here):
    """This computer's port [here] leads to where the television listens."""
    tv.adb('forward', f'tcp:{here}', f'tcp:{port}')
    tv.shell(f'iptables -t nat -A OUTPUT -p tcp -d 127.0.0.1 --dport {port} -j DNAT --to-destination {address}:{port}')


def invitation(tv, phone):
    """The link in the television's code, and the phone's way to it: two emulators do not see each other, so it goes
    through this computer."""
    address, port, code = code_of(tv)
    open_door(tv, address, port, DOOR)
    phone.shell('iptables -t nat -S OUTPUT | grep -- "-d {0}/" | sed s/-A/-D/ | while read rule; do iptables -t nat $rule; done; '
                'iptables -t nat -A OUTPUT -p tcp -d {0} -j DNAT --to-destination 10.0.2.2:{1}'.format(address, DOOR))
    return f'glitch://link/to-listener/{address}:{port}/{code}'


def move_in(tv):
    """Gives the television its address at home over the emulator's own: the app shows the last one Android has."""
    tv.shell(f'ip addr show wlan0 | grep -q {TV_ADDRESS} || ip addr add {TV_ADDRESS}/24 dev wlan0')


def record(tv, phone, language):
    folder = work / language / 'tv'
    if folder.exists():
        shutil.rmtree(folder)
    phone.bring_data(f'added.{language}')
    tv.forget_everything()
    move_in(tv)
    for device, name in zip((tv, phone), NAMES):
        device.shell(f"settings put global device_name '{name}'")
    phone.start_app()
    phone.shell('input keyevent HOME')
    tv.start_app()
    marks = []
    on_tv = Recorder(tv, language, folder, 'tv', tv.clock_ahead(), marks)
    on_phone = Recorder(phone, language, folder, 'phone', phone.clock_ahead(), marks)
    print(f'== tv {language}', flush=True)
    try:
        steps(Pair(on_tv, on_phone, lambda: invitation(tv, phone)))
    finally:
        on_tv.stop()
        on_phone.stop()


def make_take(language):
    folder = work / language / 'tv'
    marks = json.loads((folder / 'marks.json').read_text('utf8'))
    alone = lambda rehearsal: steps(Pair(rehearsal, rehearsal))
    take(folder, with_words_of(alone, marks, language), work.parent / 'takes', 'tv', language)


def main():
    first = sys.argv[1]
    for language in [a for a in sys.argv[2:] if a in LANGUAGES] or LANGUAGES:
        if first != '--take':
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
                record(tv, phone, language)
            finally:
                end(provider)
        make_take(language)


if __name__ == '__main__':
    main()
