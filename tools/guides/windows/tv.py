"""The transfer from the computer: the app in the Windows machine and a television's emulator, on one clock.

  python windows/tv.py <apk> [en|ru]          after record.py: the window starts from the state «connect» left
  python windows/tv.py --take [en|ru]         only makes the take again from what is recorded

The television of emulator.sh is running; the machine as for record.py. The two meet through relay.py and
tun2socks.exe in the work folder: go build in github.com/glitch-vpn/tun2socks.
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))

from compose import take
from device import end
from machine import HERE as THERE, PowerShell, WindowsMachine
from recorder import Recorder, with_words_of
from scenes import PROVIDER
from tv import DOOR, NAMES, TV_ADDRESS, Pair, Television, add_and_open_home, code_of, move_in, open_door
from words import LANGUAGES

NAME = 'tv-windows'
CLICK = dict(en='Click {}', ru='Нажмите {}')
work = pathlib.Path(os.environ['GUIDE_WORK'])


def steps(pair):
    tv, window = pair.tv, pair.phone
    address, code = pair.join()
    tv.begin()
    window.begin()
    tv.look(dict(en='Open Glitch on the TV', ru='Откройте Glitch на телевизоре'), seconds=4, stands=3)
    window.tap('serverSelection.change', CLICK)
    window.tap('accessibility.moreOptions', CLICK, beside=PROVIDER)
    window.tap('deviceLink.sendToTv', CLICK)
    window.tap('deviceLink.address', CLICK)
    window.fill(address)
    window.rest(1.5)
    window.tap('deviceLink.code', CLICK)
    window.fill(code)
    window.rest(1.5)
    window.tap('deviceLink.connect', CLICK, rest=2)
    window.tap('deviceLink.send', CLICK, rest=2, stands=2)
    add_and_open_home(tv)
    window.go_at(1)
    window.keep_film()


def meet(tv, device):
    """The machine's way to the television; answers what is typed and the relay's process here."""
    address, port, code = code_of(tv)
    open_door(tv, address, port, DOOR)
    device.as_user('relay', f'{THERE}\\python\\pythonw.exe', f'{THERE}\\relay.py inside')
    time.sleep(4)
    relay = subprocess.Popen([sys.executable, HERE / 'relay.py', 'outside', device.address, str(DOOR)])
    return (f'{address}:{port}', f'{code[:3]}-{code[3:]}'), relay


def make_way(device):
    """In the machine the television's address leads to relay.py, over an adapter of its own as another device's would."""
    for file in HERE / 'relay.py', work / 'tun2socks.exe':
        device.machine.run(f"Copy-Item '{file}' {THERE} -ToSession $s -Force")
    device.machine.inside(
        f'Get-Process tun2socks -ErrorAction SilentlyContinue | Stop-Process -Force\n'
        # Windows asks about a program the first time it listens and blocks it until it is answered.
        "Get-NetFirewallRule | Where-Object { $_.DisplayName -match 'python|relay' } | Remove-NetFirewallRule\n"
        f'$null = New-NetFirewallRule -DisplayName relay -Direction Inbound -Program {THERE}\\python\\pythonw.exe -Action Allow\n'
        f'Copy-Item {THERE}\\app\\wintun.dll {THERE}\n'
        f"Start-Process {THERE}\\tun2socks.exe -ArgumentList '--device tun://relay --proxy http://127.0.0.1:28710' "
        f'-WorkingDirectory {THERE} -WindowStyle Hidden\n'
        'for ($i = 0; $i -lt 50 -and -not (Get-NetAdapter relay -ErrorAction SilentlyContinue); $i++) { Start-Sleep -Milliseconds 200 }\n'
        '$null = New-NetIPAddress -InterfaceAlias relay -IPAddress 198.18.7.1 -PrefixLength 30\n'
        f'$null = New-NetRoute -InterfaceAlias relay -DestinationPrefix {TV_ADDRESS}/32 -NextHop 198.18.7.2 -PolicyStore ActiveStore')


def record(tv, device, language):
    folder = work / language / NAME
    if folder.exists():
        shutil.rmtree(folder)
    device.bring_data(f'added.{language}')
    device.start_app()
    tv.forget_everything()
    move_in(tv)
    tv.shell(f"settings put global device_name '{NAMES[0]}'")
    # The code lasts two minutes, so the television is the last to start.
    tv.start_app()
    typed, relay = meet(tv, device)
    marks = []
    on_tv = Recorder(tv, language, folder, 'tv', tv.clock_ahead(), marks)
    on_window = Recorder(device, language, folder, 'window', 0.0, marks)
    print(f'== {NAME} {language}', flush=True)
    try:
        steps(Pair(on_tv, on_window, lambda: typed))
    finally:
        on_tv.stop()
        on_window.stop()
        end(relay)


def make_take(language):
    folder = work / language / NAME
    marks = json.loads((folder / 'marks.json').read_text('utf8'))
    alone = lambda rehearsal: steps(Pair(rehearsal, rehearsal, lambda: ('', '')))
    take(folder, with_words_of(alone, marks, language), work.parent / 'takes', NAME, language)


def main():
    first = sys.argv[1]
    for language in [a for a in sys.argv[2:] if a in LANGUAGES] or LANGUAGES:
        if first != '--take':
            provider = subprocess.Popen(
                [sys.executable, HERE.parent / 'provider.py', work, language],
                stdout=open(work / 'provider.log', 'w'), stderr=subprocess.STDOUT)
            try:
                tv = Television('emulator-5586', 320, 28544, work)
                tv.use_language(language)
                tv.prepare(work / 'ca.pem')
                tv.install(first)
                device = WindowsMachine(work, PowerShell(), 150)
                device.use_language(language)
                device.start_provider(language)
                make_way(device)
                record(tv, device, language)
            finally:
                end(provider)
        make_take(language)


if __name__ == '__main__':
    main()
