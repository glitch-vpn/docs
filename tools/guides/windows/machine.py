"""The app in a Hyper-V machine: PowerShell Direct for the machine, Marionette for the app, ffmpeg inside it for the
picture. Nothing runs on this computer but the driving.

GUIDE_VM names the machine, GUIDE_VM_USER its administrator, GUIDE_VM_PASSWORD_FILE the file with the password.
"""
import os
import pathlib
import re
import subprocess
import time

import websocket

from device import LOCALES, Device, middle
from scenes import LINK, SECOND_LINK, own_links

HERE = r'C:\guide'


class PowerShell:
    """One PowerShell with a session open to the machine: a new session for each command would cost seconds."""

    def __init__(self):
        self.process = subprocess.Popen(
            ['powershell', '-NoProfile', '-NonInteractive', '-Command', '-'], stdin=subprocess.PIPE,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf8', errors='replace')
        self.run('[Console]::OutputEncoding = [Text.Encoding]::UTF8')
        name, user = os.environ['GUIDE_VM'], os.environ['GUIDE_VM_USER']
        file = os.environ['GUIDE_VM_PASSWORD_FILE']
        self.run(f"$p = ConvertTo-SecureString ((Get-Content '{file}' -Raw).Trim()) -AsPlainText -Force")
        self.run(f"$c = New-Object System.Management.Automation.PSCredential('{user}', $p)")
        self.run(f"$s = $null; for ($i = 0; $i -lt 60 -and -not $s; $i++) {{ try {{ $s = New-PSSession -VMName '{name}' "
                 '-Credential $c -ErrorAction Stop } catch { Start-Sleep 3 } }; [bool]$s')

    def run(self, command):
        """[command] is one line."""
        self.process.stdin.write(f'{command}\nWrite-Output "`n=done="\n')
        self.process.stdin.flush()
        lines = []
        for line in self.process.stdout:
            if line.strip() == '=done=':
                return '\n'.join(lines).strip()
            lines.append(line.rstrip())
        raise SystemExit('PowerShell ended:\n' + '\n'.join(lines))

    def inside(self, command):
        return self.run('Invoke-Command $s { ' + command.replace('\n', '; ') + ' }')


class WindowsMachine(Device):
    kind = 'window'

    def __init__(self, work, shell, percent):
        super().__init__('windows', 160 * percent / 100, 18600, work)
        self.machine = shell
        self.address = shell.inside(
            "(Get-NetIPAddress -AddressFamily IPv4 -InterfaceAlias Ethernet* | Where-Object { $_.IPAddress -notmatch "
            "'^(169\\.254|192\\.0\\.2)\\.' } | Select-Object -First 1).IPAddress")

    def time(self):
        """This computer's clock: the presses go from here."""
        return time.time()

    def screenshot(self, file):
        self.machine.inside(f'Remove-Item {HERE}\\shot.png -ErrorAction SilentlyContinue')
        self.as_user('shot', 'conhost.exe', '--headless powershell.exe -NoProfile -ExecutionPolicy Bypass '
                     f'-File {HERE}\\shot.ps1')
        self.machine.inside(f'for ($i = 0; $i -lt 100 -and -not (Test-Path {HERE}\\shot.png); $i++) '
                            '{ Start-Sleep -Milliseconds 200 }')
        self.machine.run(f"Copy-Item -FromSession $s '{HERE}\\shot.png' '{file}' -Force")

    def as_user(self, name, program, arguments=''):
        """Starts a program on the desktop of whoever is signed in there."""
        self.machine.inside(
            f"$a = New-ScheduledTaskAction -Execute '{program}'{f" -Argument '{arguments}'" if arguments else ''}\n"
            f"$p = New-ScheduledTaskPrincipal -UserId '{os.environ['GUIDE_VM_USER']}' -LogonType Interactive "
            '-RunLevel Limited\n'
            f"$null = Register-ScheduledTask -TaskName '{name}' -Action $a -Principal $p -Force\n"
            f"Start-ScheduledTask -TaskName '{name}'")

    def start_provider(self, language):
        self.machine.inside('Get-Process python* -ErrorAction SilentlyContinue | Stop-Process -Force')
        self.as_user('provider', f'{HERE}\\python\\pythonw.exe', f'{HERE}\\provider.py {HERE}\\work {language} own')
        time.sleep(4)

    def use_language(self, language):
        """The language the app takes from Windows at its first start; prepare.ps1 brought its pack."""
        self.machine.inside(r"Set-ItemProperty 'HKCU:\Control Panel\Desktop' PreferredUILanguages -Type MultiString "
                            f"-Value '{LOCALES[language]}'")

    def film_wide(self, width):
        """The window grows to that many logical pixels in the film; 0 films it as it is."""
        self.machine.inside(f"Set-Content {HERE}\\wide.txt {round(width * self.scale / 2) * 2}" if width else
                            f'Remove-Item {HERE}\\wide.txt -ErrorAction SilentlyContinue')

    def start_program(self, name):
        """A harmless program of that name, which prepare.ps1 brought: it only waits."""
        self.as_user('program', f'C:\\Games\\{name}')

    def quiet_others(self, quiet=True):
        """Keeps every other program of the machine off the network: the log then holds the request that is filmed alone."""
        programs = f'{HERE}\\app\\glitch.exe', f'{HERE}\\app\\glitch_vpn_core_service.exe', r'C:\Windows\System32\curl.exe'
        allowed = ''.join(f"$null = New-NetFirewallRule -DisplayName alone -Direction Outbound -Program '{p}' -Action Allow\n"
                          for p in programs) if quiet else ''
        self.machine.inside(
            'Get-NetFirewallRule -DisplayName alone -ErrorAction SilentlyContinue | Remove-NetFirewallRule\n' + allowed
            + f"Set-NetFirewallProfile -All -DefaultOutboundAction {'Block' if quiet else 'Allow'}")

    def fail_once(self):
        """One request that no server answers. Its address is given, so no other program has to be let out to ask for it."""
        self.as_user('request', 'conhost.exe', '--headless curl.exe -s -m 4 --resolve shop.example.org:8443:203.0.113.80 '
                     'http://shop.example.org:8443/')
        time.sleep(5)

    def copy(self, text):
        # A plain file and a plain script: Defender takes a command given encoded for an attack and stops it.
        file = self.work / 'copy.txt'
        file.write_text(text, 'utf8', newline='')
        self.machine.run(f"Copy-Item '{file}' {HERE} -ToSession $s -Force")
        self.as_user('copy', 'conhost.exe',
                     f'--headless powershell.exe -NoProfile -ExecutionPolicy Bypass -File {HERE}\\copy.ps1')
        time.sleep(4)

    def copy_own(self, which, language):
        lines = [line for link in (SECOND_LINK, LINK) for line in self.machine.inside(
            f"(New-Object Net.WebClient).DownloadString('{link}')").splitlines()]
        self.copy(own_links([lines[0], lines[1], lines[-1]], language)[which])

    def stop_app(self):
        self.machine.inside('Get-Process glitch -ErrorAction SilentlyContinue | Stop-Process -Force')
        time.sleep(1.5)

    def forget_everything(self):
        """The app as after its installation, with no session left in the service."""
        self.stop_app()
        self.machine.inside('Restart-Service GlitchVpnCore -Force\n'
                            '$env:APPDATA, $env:LOCALAPPDATA | ForEach-Object { Get-ChildItem $_ -Directory -Filter app.glitch.vpn* } '
                            '| Remove-Item -Recurse -Force')

    def folders(self, action):
        """[action] for each folder of the app's data as $_, with $to for the one it is kept in under $kept."""
        return ('foreach ($of in $env:APPDATA, $env:LOCALAPPDATA) { $to = Join-Path $kept (Split-Path $of -Leaf); '
                + action + ' }')

    def keep_data(self, name):
        self.stop_app()
        self.machine.inside(
            f"$kept = '{HERE}\\state\\{name}'\nRemove-Item $kept -Recurse -Force -ErrorAction SilentlyContinue\n"
            + self.folders('New-Item -ItemType Directory -Force $to | Out-Null; Get-ChildItem $of -Directory '
                           '-Filter app.glitch.vpn* | Copy-Item -Destination $to -Recurse -Force'))

    def has_data(self, name):
        return self.machine.inside(f"Test-Path '{HERE}\\state\\{name}'") == 'True'

    def bring_data(self, name):
        self.forget_everything()
        self.machine.inside(f"$kept = '{HERE}\\state\\{name}'\n"
                            + self.folders('Get-ChildItem $to -Directory | Copy-Item -Destination $of -Recurse -Force'))

    def start_app(self):
        self.stop_app()
        self.as_user('glitch', 'explorer.exe', f'"{HERE}\\app\\glitch.exe"')
        (self.work / f'{self.serial}.uri').write_text(f'ws://{self.address}:{self.vm_port}/ws')
        self.wait('the app', self.answers, 90)
        self.wait('its window', self.elements, 60)
        time.sleep(2)

    def answers(self):
        try:
            self.attach()
            return True
        except (OSError, KeyError, websocket.WebSocketException):
            time.sleep(1)
            return False

    def tap(self, x, y):
        at = time.time()
        self.ask('ext.flutter.marionette.tap', x=str(x / self.scale), y=str(y / self.scale))
        return at

    def open_menu(self, x, y):
        at = time.time()
        self.ask('ext.flutter.marionette.secondaryTap', x=str(x / self.scale), y=str(y / self.scale))
        return at

    def press_enter(self):
        self.ask('ext.flutter.marionette.pressKey', key='enter')

    def type_text(self, text):
        self.ask('ext.flutter.marionette.enterText', focused='true', input=text)

    def is_on(self, row):
        """Whether the switch on the row of that name is on."""
        height = self.place_in_app(row)[1] / self.scale
        switches = [e for e in self.elements() if e['type'] == 'GlitchToggle' and e.get('bounds')]
        return min(switches, key=lambda e: abs(middle(e)[1] - height))['text'] == 'on'

    def scroll_to(self, text, page=730, step=320, slowed=3):
        """Goes down with the wheel until [text] stands well inside the window: Marionette's own way there is a jump."""
        for _ in range(12):
            place = self.place_in_app(text)
            if place and place[1] / self.scale < page * 0.8:
                return
            self.machine.inside(f'Remove-Item {HERE}\\wheel.txt -ErrorAction SilentlyContinue')
            self.as_user('wheel', 'conhost.exe', '--headless powershell.exe -NoProfile -ExecutionPolicy Bypass '
                         f'-File {HERE}\\wheel.ps1 {step} {slowed}')
            self.machine.inside(f'for ($i = 0; $i -lt 100 -and -not (Test-Path {HERE}\\wheel.txt); $i++) '
                                '{ Start-Sleep -Milliseconds 200 }')
        self.wait(f'«{text}»', lambda: self.place_in_app(text), 5)

    def slow_down(self, times):
        self.ask('ext.flutter.timeDilation', timeDilation=f'{times}.0')

    def start_recording(self):
        self.film = True
        # Without a console of its own, which would open over the app.
        self.as_user('record', 'conhost.exe', f'--headless {HERE}\\record.cmd')
        time.sleep(5)

    def stop_recording(self, folder=None, name=None):
        if self.film:
            self.machine.inside(
                f"Set-Content {HERE}\\stop.txt stop\nwhile (-not (Test-Path {HERE}\\record.log))"
                ' { Start-Sleep -Milliseconds 200 }')
            self.film = False
        if folder:
            film, log = folder / f'{name}.mp4', folder / 'record.log'
            for there, here in (('raw.mp4', film), ('record.log', log)):
                self.machine.run(f"Copy-Item -FromSession $s '{HERE}\\{there}' '{here}' -Force")
            # ffmpeg says when it took the first frame, on the machine's own clock.
            began = re.search(r'start: (\d+\.\d+)', log.read_text('utf8', 'replace'))
            return film.name, float(began[1]) - self.machine_ahead()

    def machine_ahead(self):
        """How far the machine's clock is from this computer's, by the quickest of a few questions."""
        best = None
        for _ in range(8):
            asked = time.time()
            there = float(self.machine.inside(
                "([DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds() / 1000).ToString([cultureinfo]::InvariantCulture)"))
            took = time.time() - asked
            if best is None or took < best[0]:
                best = took, there - asked - took / 2
        return best[1]
