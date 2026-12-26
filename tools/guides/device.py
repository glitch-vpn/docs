"""One Android emulator and the app on it: adb for what the system draws, the app's own Marionette for what the app
draws. Only the serial it is given is ever touched.
"""
import json
import os
import pathlib
import re
import shutil
import ssl
import subprocess
import time
import urllib.request
import xml.etree.ElementTree as ElementTree

import websocket

from scenes import LINK, SECOND_LINK, own_links

PACKAGE = os.environ.get('GUIDE_PACKAGE', 'io.github.glitchvpn.glitch')
DATA = f'/data/data/{PACKAGE}'
LOCALES = {'en': 'en-US', 'ru': 'ru-RU'}


def end(process):
    """Ends the process and what it started: a virtual environment's python on Windows only starts the real one."""
    if os.name == 'nt':
        subprocess.run(['taskkill', '/T', '/F', '/PID', str(process.pid)], capture_output=True)
    else:
        process.kill()


class Stopped(Exception):
    """A step the app did not follow: a label that changed, a screen that did not come."""


class Device:
    kind = 'phone'
    # The curve of its screen's corners, in its own pixels, where the system says it.
    corner = None

    def __init__(self, serial, density, vm_port, work):
        self.serial, self.scale, self.vm_port = serial, density / 160, vm_port
        self.work = pathlib.Path(work)
        self.service = None
        self.film = None
        self.asked = 0
        # Every text the app had on the screen while it was filmed, in the order they came.
        self.said = {}

    # The system

    def adb(self, *arguments, check=True):
        done = subprocess.run(['adb', '-s', self.serial, *arguments], capture_output=True)
        if check and done.returncode:
            raise Stopped(f'adb {arguments}: {done.stdout.decode()} {done.stderr.decode()}')
        return done.stdout.decode('utf8', 'replace')

    def shell(self, command, check=True):
        return self.adb('shell', command, check=check)

    def time(self):
        return int(self.shell('date +%s%N')) / 1e9

    def screenshot(self, file):
        done = subprocess.run(['adb', '-s', self.serial, 'exec-out', 'screencap', '-p'], capture_output=True)
        pathlib.Path(file).write_bytes(done.stdout)

    def wait(self, what, ready, seconds=40):
        end = time.time() + seconds
        while time.time() < end:
            found = ready()
            if found:
                return found
            time.sleep(0.25)
        self.screenshot(self.work / 'failed.png')
        raise Stopped(f'Gave up waiting for {what}: see {self.work / "failed.png"}')

    def booted(self):
        return self.shell('getprop sys.boot_completed', check=False).strip() == '1'

    def use_language(self, language):
        """Restarts Android's own screens in the language, which the app follows."""
        if self.shell('getprop persist.sys.locale').strip() == LOCALES[language]:
            return
        self.shell(f'setprop persist.sys.locale {LOCALES[language]}; setprop sys.boot_completed 0; '
                   'setprop ctl.restart zygote')
        time.sleep(8)
        self.wait('Android', self.booted, 300)
        time.sleep(12)

    def prepare(self, authority_file):
        """Trusts the recording's own certificates and sends the documentation addresses and the geo databases' to the made-up provider."""
        self.adb('wait-for-device')
        self.wait('Android', self.booted, 600)
        self.adb('root', check=False)
        time.sleep(3)
        self.adb('wait-for-device')
        self.adb('push', str(authority_file), '/data/local/tmp/26b260e3.0')
        self.shell('''
          cp /system/etc/hosts /data/local/tmp/hosts
          for h in sub.example.com sub.example.net github.com; do
            grep -q $h /data/local/tmp/hosts || echo "192.0.2.10 $h" >> /data/local/tmp/hosts
          done
          chmod 644 /data/local/tmp/hosts; chcon u:object_r:system_file:s0 /data/local/tmp/hosts
          mount | grep -q /system/etc/hosts || mount --bind /data/local/tmp/hosts /system/etc/hosts
          mkdir -p /data/local/tmp/cacerts
          for store in /system/etc/security/cacerts /apex/com.android.conscrypt/cacerts; do
            if [ -d $store ] && [ ! -f $store/26b260e3.0 ]; then
              cp $store/* /data/local/tmp/cacerts/; cp /data/local/tmp/26b260e3.0 /data/local/tmp/cacerts/
              chmod 755 /data/local/tmp/cacerts; chmod 644 /data/local/tmp/cacerts/*
              chcon -R u:object_r:system_file:s0 /data/local/tmp/cacerts
              mount --bind /data/local/tmp/cacerts $store
              for zygote in $(pidof zygote zygote64); do
                nsenter --mount=/proc/$zygote/ns/mnt -- /system/bin/mount --bind /data/local/tmp/cacerts $store
              done
            fi
          done
          iptables -t nat -F OUTPUT
          iptables -t nat -A OUTPUT -p tcp -d 192.0.2.10 --dport 443 -j DNAT --to-destination 10.0.2.2:28581
          for n in 1 2 3 4 5 6; do
            iptables -t nat -A OUTPUT -p tcp -d 192.0.2.4$n --dport 443 -j DNAT --to-destination 10.0.2.2:2859$n
          done
          settings put global sysui_demo_allowed 1
          settings put system screen_off_timeout 2147483647
          settings put secure immersive_mode_confirmations confirmed
          cmd uimode night yes
          svc power stayon true
        ''', check=False)

    def round_corners(self):
        """Makes the screen that of a phone with curved corners: the system then keeps its status bar clear of them."""
        for of in 'android.internal', 'android.systemui':
            self.shell(f'cmd overlay enable com.{of}.emulation.pixel_6a')
        self.corner = int(self.wait('the round corners', lambda: re.search(
            r'RoundedCorner\{position=TopLeft, radius=([1-9]\d*)', self.shell('dumpsys window displays')))[1])

    def tidy_status_bar(self):
        """Ten o'clock, a full battery, Wi-Fi, no notifications."""
        demo = 'am broadcast -a com.android.systemui.demo -e command'
        self.shell(f'{demo} enter; {demo} clock -e hhmm 1000; {demo} battery -e level 100 -e plugged false; '
                   f'{demo} network -e wifi show -e level 4 -e fully true; {demo} network -e mobile hide; '
                   f'{demo} notifications -e visible false')

    # The app

    def install(self, apk):
        """Over what is there: an uninstall would take the key every saved state is read with."""
        self.adb('install', '-r', str(apk))

    def forget_everything(self):
        """The app as after its first installation, with Android's own questions unanswered."""
        self.shell(f'''
          am force-stop {PACKAGE}
          find {DATA} -mindepth 1 -maxdepth 1 ! -name lib -exec rm -rf {{}} +
          appops set {PACKAGE} ACTIVATE_VPN default
          pm revoke {PACKAGE} android.permission.POST_NOTIFICATIONS
          pm clear-permission-flags {PACKAGE} android.permission.POST_NOTIFICATIONS user-set user-fixed
          dumpsys deviceidle whitelist -{PACKAGE}
        ''', check=False)

    def allow_notifications(self):
        self.shell(f'pm grant {PACKAGE} android.permission.POST_NOTIFICATIONS')

    def keep_data(self, name):
        self.shell(f'am force-stop {PACKAGE}; tar -C {DATA} -cf /data/local/tmp/{name}.tar --exclude=./cache '
                   f'--exclude=./code_cache .')

    def bring_data(self, name):
        self.shell(f'''
          am force-stop {PACKAGE}
          owner=$(stat -c %u {DATA})
          find {DATA} -mindepth 1 -maxdepth 1 ! -name lib -exec rm -rf {{}} +
          tar -C {DATA} -xf /data/local/tmp/{name}.tar && chown -R $owner:$owner {DATA} && restorecon -RF {DATA}
          appops set {PACKAGE} ACTIVATE_VPN allow
          dumpsys deviceidle whitelist -{PACKAGE}
        ''')
        self.allow_notifications()

    def has_data(self, name):
        return self.shell(f'ls /data/local/tmp/{name}.tar', check=False).strip() != ''

    def start_app(self):
        self.shell(f'am force-stop {PACKAGE}; am force-stop com.android.settings; logcat -c')
        self.open_app()

    def open_app(self):
        category = 'LEANBACK_LAUNCHER' if self.scale < 2 else 'LAUNCHER'
        self.shell(f'monkey -p {PACKAGE} -c android.intent.category.{category} 1')
        line = self.wait('the app', lambda: re.search(
            r'http://127\.0\.0\.1:(\d+)/([^/\s]+)/', self.adb('logcat', '-d', '-s', 'flutter')), 120)
        self.adb('forward', f'tcp:{self.vm_port}', f'tcp:{line[1]}')
        (self.work / f'{self.serial}.uri').write_text(f'ws://127.0.0.1:{self.vm_port}/{line[2]}/ws')
        self.attach()
        self.wait('the app', self.elements)
        # Its widgets are there before its window: until the splash screen goes, a tap is lost.
        self.wait('its window', lambda: f'Displayed {PACKAGE}' in self.adb('logcat', '-d', '-s', 'ActivityTaskManager'))
        time.sleep(1.5)

    def attach(self):
        address = (self.work / f'{self.serial}.uri').read_text()
        self.service = websocket.create_connection(address, timeout=30, suppress_origin=True)
        # The door opens before the app has started behind it.
        self.isolate = self.wait('the app', lambda: self.request('getVM')['result']['isolates'])[0]['id']

    def request(self, method, **parameters):
        self.asked += 1
        self.service.send(json.dumps(dict(jsonrpc='2.0', id=self.asked, method=method, params=parameters)))
        while (answer := json.loads(self.service.recv())).get('id') != self.asked:
            pass
        return answer

    def ask(self, method, **parameters):
        return self.request(method, isolateId=self.isolate, **parameters)

    def elements(self):
        found = self.ask('ext.flutter.marionette.interactiveElements').get('result', {}).get('elements', [])
        if self.film:
            self.said |= dict.fromkeys(element['text'] for element in found if element.get('text'))
        return found

    def place_in_app(self, text, beside=None, which=-1):
        """The centre, in pixels, of what says exactly [text]; with [beside], of the one on that text's line."""
        shown = [e for e in self.elements() if e.get('bounds')]
        found = [e for e in shown if e.get('text') == text]
        if beside:
            rows = [middle(e)[1] for e in shown if e.get('text') == beside]
            if not rows:
                return None
            found.sort(key=lambda e: -abs(middle(e)[1] - rows[-1]))
        if not found or not -len(found) <= which < len(found):
            return None
        x, y = middle(found[which])
        return round(x * self.scale), round(y * self.scale)

    def place_in_system(self, text):
        self.shell('uiautomator dump /data/local/tmp/view.xml', check=False)
        try:
            tree = ElementTree.fromstring(self.shell('cat /data/local/tmp/view.xml', check=False))
        except ElementTree.ParseError:
            return None
        for node in tree.iter('node'):
            if text.lower() in (node.get('text', '').lower(), node.get('content-desc', '').lower()):
                left, top, right, bottom = map(int, re.findall(r'\d+', node.get('bounds')))
                return (left + right) // 2, (top + bottom) // 2
        return None

    def type_text(self, text):
        if not text.isascii():
            self.ask('ext.flutter.marionette.enterText', focused='true', input=text)
            return
        for part in range(0, len(text), 3):
            self.shell(f"input text '{text[part:part + 3]}'")

    def quiet_others(self):
        """Keeps every other app out of the tunnel: the log then holds the request that is filmed alone."""
        rule = 'OUTPUT -o tun0 -m owner --uid-owner 10000-19999 -j REJECT'
        self.shell(f'iptables -D {rule} 2>/dev/null; iptables -I {rule}')

    def fail_once(self):
        """One request that no server answers."""
        self.shell("su shell sh -c 'echo | nc -w 4 shop.example.org 8443'", check=False)

    def place_containing(self, text):
        found = [e for e in self.elements() if e.get('bounds') and text in (e.get('text') or '')]
        return found and [round(v * self.scale) for v in middle(found[-1])]

    def copy(self, text):
        """Puts the text into the clipboard through the emulator's own door: the shell has no way to."""
        import grpc
        data, length, size = text.encode(), len(text.encode()), b''
        while length > 127:
            size, length = size + bytes([length & 127 | 128]), length >> 7
        with grpc.insecure_channel(f"127.0.0.1:{int(self.serial.split('-')[1]) + 3000}") as door:
            door.unary_unary('/android.emulation.control.EmulatorController/setClipboard')(
                b'\x0a' + size + bytes([length]) + data, timeout=10)
        time.sleep(1)

    def own(self, language):
        trusting = ssl._create_unverified_context()
        lines = []
        for link in SECOND_LINK, LINK:
            host, path = link.removeprefix('https://').split('/', 1)
            asked = urllib.request.Request(f'https://127.0.0.1:28581/{path}', headers={'Host': host})
            lines += urllib.request.urlopen(asked, context=trusting).read().decode().splitlines()
        return own_links([lines[0], lines[1], lines[-1]], language)

    def copy_own(self, which, language):
        self.copy(self.own(language)[which])

    def press_key(self, name):
        """A key of the remote, by Android's name for it, and when it was pressed."""
        return int(self.shell(f'date +%s%N; input keyevent KEYCODE_{name}').split()[0]) / 1e9

    def hold_ok(self, seconds=0.9):
        """OK held down, and when it went down. `input` lets go of a long press at once, so this one is the keyboard's own."""
        keyboard = re.search(r'(/dev/input/event\d+)\s+name:\s+"qwerty2"', self.shell('getevent -p'))[1]
        def turn(down):
            return f'sendevent {keyboard} 1 28 {down}; sendevent {keyboard} 0 0 0'
        return int(self.shell(f'date +%s%N; {turn(1)}; sleep {seconds}; {turn(0)}').split()[0]) / 1e9

    def press_enter(self):
        self.shell('input keyevent 66')

    def press_back(self):
        self.shell('input keyevent 4')

    # The recording

    def start_recording(self):
        """The emulator films its own screen: Android's screenrecord encodes in the guest and keeps a third of the
        frames. Its film starts when it answers."""
        self.tidy_status_bar()
        time.sleep(3)
        self.film = self.work / f'{self.serial}.webm'
        self.film.unlink(missing_ok=True)
        ahead = self.clock_ahead()
        self.adb('emu', 'screenrecord', 'start', '--fps', '60', '--bit-rate', '16000000', '--time-limit', '175',
                 str(self.film))
        self.began = time.time() + ahead
        time.sleep(3)

    def slow_down(self, times):
        """Runs the animations of the app and of Android that many times slower."""
        self.ask('ext.flutter.timeDilation', timeDilation=f'{times}.0')
        self.shell('; '.join(f'settings put global {scale}_scale {times}' for scale in (
            'window_animation', 'transition_animation', 'animator_duration')))

    def stop_recording(self, folder=None, name=None):
        """Puts the film into [folder]; answers its name there and when it began, on the device's clock."""
        if self.film:
            self.adb('emu', 'screenrecord', 'stop', check=False)
            time.sleep(2)
        if folder:
            film = f'{name}{self.film.suffix}'
            shutil.move(self.film, folder / film)
            self.film = None
            return film, self.began

    def clock_ahead(self):
        """How far the device's clock is from this computer's, by the quickest of a few questions."""
        best = None
        for _ in range(8):
            asked = time.time()
            there = self.time()
            took = time.time() - asked
            if best is None or took < best[0]:
                best = took, there - asked - took / 2
        return best[1]

    def open_menu(self, x, y):
        """A finger held on the point, and when it came down."""
        return int(self.shell(f'date +%s%N; input swipe {x} {y} {x} {y} 800').split()[0]) / 1e9

    def tap(self, x, y):
        """Touches the point and says when, on the device's own clock."""
        return int(self.shell(f'date +%s%N; input tap {x} {y}').split()[0]) / 1e9


def middle(element):
    box = element['bounds']
    return box['x'] + box['width'] / 2, box['y'] + box['height'] / 2
