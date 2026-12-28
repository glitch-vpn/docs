"""Shared television setup for tv_alone.py and tv_and_phone.py."""
import re
import time

from device import Device

# The address a home network would give the television.
TV_ADDRESS = '192.168.1.24'
# This computer's port that leads to the television: the television's own number may be taken here.
DOOR = 28545
# As devices are called: the app puts the name into a sentence, where a Russian word would need its case.
NAMES = ('Android TV', 'Pixel 6a')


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
