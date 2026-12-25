"""Records the guides that differ in Windows, in the machine prepare.ps1 made ready.

  python windows/record.py [--take] [en|ru] [guide ...]     everything when none is named

--take only makes the takes again from what is recorded. GUIDE_APP and GUIDE_WORK as for the phone; the machine's names as
in machine.py. GUIDE_PERCENT is the scale of the machine's desktop, 150 without it: layouts wants 125, or
the table's wide window does not fit the machine's screen.
"""
import json
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))

from compose import take
from machine import PowerShell, WindowsMachine
from recorder import Recorder, with_words_of
from scenes import GERMANY, NORTH, OFFICE, OWN, SOUTH, NETHERLANDS, PROVIDER, RUSSIA, SECOND_LINK, SITE_ADDRESS, SOUGHT
from words import LANGUAGES

CLICK = dict(en='Click {}', ru='Нажмите {}')
LINK = 'https://sub.example.com/u/3fK9wQ7t'
DONE = dict(en='Done', ru='Готово')
CONNECTED, DISCONNECTED = dict(en='Connected', ru='Подключено'), dict(en='Not connected', ru='Не подключено')
ADDED = dict(en='What came of each link', ru='Что вышло с каждой ссылкой')
NEW_NAME = dict(en='Type the name', ru='Введите название')
# While a geo database comes down: a reconnect before it is there is refused.
GEO = 12
EDGE, PROGRAM = 'Microsoft Edge', 'GameLauncher.exe'
# How wide the window of Home's table is.
TABLE = 1180
# At 125 %, the triangle of Home's list, which becomes a square.
PLAY = (120, 98)

work = pathlib.Path(os.environ['GUIDE_WORK'])


def connect(r):
    """From the first start; what comes after starts from where it ends."""
    r.device.copy(LINK)
    r.begin()
    r.say_first(dict(en="Copy your provider's link", ru='Скопируйте ссылку провайдера'))
    r.tap('onboarding.addServers.pasteLink', CLICK, side='above')
    r.tap('accessibility.paste', CLICK)
    r.tap('common.add', CLICK)
    r.tap('common.done', CLICK, rest=2)
    r.tap('common.next', CLICK)
    r.tap('common.next', CLICK)
    r.tap('common.done', CLICK)
    r.tap('connect.connect', CLICK, rest=1.5)
    r.find('connect.disconnect')
    r.end(dict(en='Connected', ru='Подключено'), shot=None)


def kill_switch(r):
    r.begin()
    r.tap('navigation.settings', dict(en='Open {}', ru='Откройте {}'), side='below', clear=30)
    r.tap('settings.tab.connection', CLICK)
    r.tap('settings.killSwitch.title', dict(en='Turn on {}', ru='Включите {}'))
    r.tap('settings.killSwitch.confirm.action', CLICK)
    r.tap('settings.killSwitch.keep.keep', CLICK, rest=1.5)
    r.end(dict(en='No VPN, no internet', ru='Без VPN интернета нет'), shot=None)


def connected(r):
    r.press('connect.connect')
    r.find('connect.disconnect')
    r.rest(4)


def open_tab(r, name):
    r.tap('navigation.settings', CLICK)
    r.tap('settings.routing.title' if name == 'routing' else f'settings.tab.{name}', CLICK)


def reconnect(r):
    r.tap('settings.routing.reconnect', CLICK)
    r.rest(4)
    r.end(DONE, shot=None)


def change_server(r):
    connected(r)
    r.begin()
    r.tap('serverSelection.change', CLICK)
    r.tap(PROVIDER, CLICK)
    r.tap(GERMANY, CLICK, rest=2)
    r.find('connect.disconnect')
    r.end(DONE, seconds=4, shot=None)


def keep_connected(r):
    r.begin()
    open_tab(r, 'general')
    r.scroll('settings.connectOnLaunch')
    r.tap('settings.launchAtSignIn', CLICK)
    r.tap('settings.connectOnLaunch', CLICK)
    r.end(DONE, shot=None)
    # Windows keeps this one outside the app's own data.
    r.press('settings.launchAtSignIn', rest=2)


def not_working(r):
    r.begin()
    open_tab(r, 'about')
    r.tap('settings.about.collectDiagnostics', CLICK)
    r.tap('diagnostics.run', CLICK)
    r.find('common.save', seconds=60)
    r.rest(1)
    r.end(DONE, left=True, at='common.save', shot=None)


def subscriptions(r):
    r.device.copy(SECOND_LINK)
    r.begin()
    r.tap('serverSelection.change', CLICK)
    r.tap(PROVIDER, CLICK)
    r.tap('serverSelection.update', CLICK)
    r.rest(3)
    r.tap('accessibility.close', CLICK)
    r.tap('accessibility.add', CLICK)
    r.tap('accessibility.paste', CLICK)
    r.tap('common.add', CLICK)
    r.tap('common.done', CLICK, rest=2)
    r.tap('serverSelection.change', CLICK)
    r.tap('accessibility.moreOptions', CLICK, beside='Second VPN')
    r.tap('home.delete', CLICK)
    r.tap('home.delete', CLICK, rest=1.5)
    r.end(DONE, shot=None)


def standard_rule(r, kind):
    r.tap('settings.routing.addRule', CLICK)
    r.tap(f'settings.routing.entryKind.{kind}', CLICK)


def standard_guide(kind, value, action=None, only=False):
    """A rule of the standard settings, from Home to Reconnect: [value] is typed, or picked when [kind] is a list."""
    def steps(r):
        connected(r)
        r.begin()
        open_tab(r, 'routing')
        if only:
            r.tap('settings.routing.mode.direct', CLICK)
        standard_rule(r, kind)
        if kind in ('site', 'ip'):
            r.type(value, SITE_ADDRESS)
        else:
            if kind == 'app':
                r.rest(2)
                r.scroll(value)
            r.tap(value, CLICK, rest=2)
        if action:
            r.tap(f'settings.routing.list.{action}', CLICK)
        r.tap(dict(en='Add 1', ru='Добавить 1') if kind == 'app' else 'common.add', CLICK)
        if kind == 'country':
            r.rest(GEO)
        reconnect(r)
    return steps


def block_ads(r):
    connected(r)
    r.begin()
    open_tab(r, 'routing')
    r.tap('settings.routing.adsPreset', CLICK)
    r.rest(GEO)
    reconnect(r)


def proxy(r):
    r.begin()
    open_tab(r, 'connection')
    r.tap('proxy.mode.systemProxy', CLICK)
    r.tap('navigation.home', CLICK)
    r.tap('connect.connect', CLICK)
    r.find('connect.disconnect')
    r.end(DONE, shot=None)


def dns(r):
    connected(r)
    r.begin()
    open_tab(r, 'routing')
    r.tap('AdGuard', CLICK, rest=1.5)
    reconnect(r)


def to_advanced(r):
    r.tap('navigation.settings', CLICK)
    r.tap('settings.advancedSettings.title', CLICK)
    r.rest(3)
    r.tap('settings.routing.title', CLICK)


def with_advanced_settings(r):
    connected(r)
    r.press('navigation.settings', rest=1.5)
    r.press('settings.advancedSettings.title', rest=3)
    r.press('navigation.home', rest=2)


def add_rule(r, kind, value, action=None):
    r.tap('settings.routing.addRule', CLICK)
    if kind != 'domain':
        r.tap(f'settings.routing.ruleKind.{kind}', CLICK)
    r.type(value, SITE_ADDRESS, field='settings.routing.entityHint')
    if action:
        r.tap(f'settings.routing.outcome.{action}', CLICK)
    r.tap('common.add', CLICK)
    if kind.startswith('geo'):
        r.rest(GEO)
    reconnect(r)


def advanced_guide(kind, value, action=None):
    def steps(r):
        with_advanced_settings(r)
        r.begin()
        open_tab(r, 'routing')
        add_rule(r, kind, value, action)
    return steps


def rules(r):
    connected(r)
    r.begin()
    to_advanced(r)
    add_rule(r, 'keyword', 'ads', 'block')


def route_to_server(r):
    connected(r)
    r.begin()
    to_advanced(r)
    r.tap('settings.routing.addRule', CLICK)
    r.type('video.example.com', SITE_ADDRESS, field='settings.routing.entityHint')
    r.tap('settings.routing.ruleOutcome.route', CLICK)
    r.tap('settings.routing.route.chooseServer', CLICK)
    r.tap(PROVIDER, CLICK, rest=1.5)
    r.tap(NETHERLANDS, CLICK, rest=1.5)
    r.tap('common.add', CLICK)
    reconnect(r)


def rule_full(r):
    """The exception to a rule for the whole domain, which is there before."""
    with_advanced_settings(r)
    r.press('navigation.settings', rest=1.5)
    r.press('settings.routing.title', rest=1.5)
    r.press('settings.routing.addRule', rest=1.5)
    r.fill('library.example.org', 'settings.routing.entityHint')
    r.press('settings.routing.outcome.direct')
    r.press('common.add', rest=2)
    r.press('settings.routing.reconnect', rest=5)
    r.press('settings.tab.general')
    r.press('navigation.home', rest=2)
    r.begin()
    open_tab(r, 'routing')
    add_rule(r, 'full', 'catalog.library.example.org')


def rule_process(r):
    r.device.start_program(PROGRAM)
    with_advanced_settings(r)
    r.begin()
    open_tab(r, 'routing')
    r.tap('settings.routing.addRule', CLICK)
    r.tap('settings.routing.ruleKind.process', CLICK)
    r.tap('settings.routing.chooseProcesses', CLICK)
    r.tap('settings.routing.appPicker.running', CLICK, rest=1.5)
    r.tap(PROGRAM, CLICK, rest=2)
    r.tap('settings.routing.outcome.block', CLICK)
    r.tap('common.add', CLICK)
    reconnect(r)


def route_chain(r):
    with_advanced_settings(r)
    r.begin()
    open_tab(r, 'routing')
    r.tap('settings.routing.addRule', CLICK)
    r.type('portal.example.org', SITE_ADDRESS, field='settings.routing.entityHint')
    r.tap('settings.routing.ruleOutcome.route', CLICK)
    r.tap('settings.routing.route.chooseServer', CLICK)
    r.tap('settings.routing.route.chain', CLICK)
    for server, line in ((GERMANY, 0), (NETHERLANDS, -1)):
        r.tap('serverSelection.change', CLICK, which=line)
        r.tap(PROVIDER, CLICK, rest=1.5)
        r.tap(server, CLICK, rest=1.5)
    r.tap('common.done', CLICK)
    r.tap('common.add', CLICK)
    reconnect(r)


def rule_ip(r):
    with_advanced_settings(r)
    r.begin()
    open_tab(r, 'routing')
    r.tap('settings.routing.ruleOutcome.direct', CLICK)
    add_rule(r, 'ip', '198.51.100.0/24')


def open_own_servers(r):
    r.tap('serverSelection.change', CLICK)
    r.tap(OWN, CLICK, rest=1.5)


def own_servers(r):
    """One server is there before, so the list that is added has one of each kind."""
    r.device.copy_own('north', r.language)
    r.press('accessibility.add')
    r.press('accessibility.paste')
    r.press('common.add', rest=2)
    r.device.copy_own('list', r.language)
    r.device.start_app()
    r.begin()
    r.tap('accessibility.add', CLICK)
    r.tap('accessibility.paste', CLICK)
    r.tap('common.add', CLICK, rest=2.5)
    r.look(ADDED, seconds=6, stands=2.5)
    # Until the notice over the list is gone.
    r.rest(18)
    r.device.copy_own('west', r.language)
    open_own_servers(r)
    r.tap(NORTH, CLICK, menu=True)
    r.tap('home.rename', CLICK, rest=1.5)
    r.type(OFFICE[r.language], NEW_NAME)
    r.enter()
    r.tap(OFFICE, CLICK, menu=True, rest=2)
    r.tap('serverSelection.serverMenu.editConfig', CLICK, rest=1.5)
    r.tap('accessibility.paste', CLICK, rest=2)
    r.tap('common.save', CLICK, rest=2)
    r.rest(2)
    open_own_servers(r)
    r.tap(SOUTH, CLICK, menu=True)
    r.tap('home.delete', CLICK, rest=1.5)
    r.tap('home.delete', CLICK, rest=2)
    r.end(DONE, shot=None)


def logs(r):
    """Some earlier lines are there to be cleared."""
    r.device.quiet_others()
    connected(r)
    r.press('navigation.info')
    r.press('logs.title')
    r.press('logs.levels.info')
    r.device.fail_once()
    r.press('logs.levels.off', rest=1.5)
    r.press('navigation.home', rest=2)
    r.begin()
    r.tap('navigation.info', CLICK, which=0)
    r.tap('logs.title', CLICK)
    r.tap('stream.clear', CLICK, rest=1.5)
    r.tap('logs.levels.info', CLICK)
    r.device.fail_once()
    r.rest(2)
    r.tap('logs.levels.off', CLICK, stands=2.5)
    r.tap('stream.pause', CLICK)
    r.tap('logs.search', CLICK)
    r.fill(SOUGHT)
    r.rest(3)
    r.tap('', CLICK, place=r.device.place_containing('sniffed domain'), rest=1.5)
    r.look(dict(en='The whole line', ru='Строка целиком'), seconds=4, stands=2.5)
    r.tap('accessibility.close', CLICK)
    r.tap('stream.clear', CLICK, rest=1.5, which=0)
    r.tap('accessibility.share', CLICK, rest=1.5)
    r.tap('shareSheet.hideAppNames', CLICK, rest=1.5)
    r.look(dict(en='What the file holds', ru='Что будет в файле'), seconds=5, stands=2.5)
    r.tap('serverSelection.share', CLICK)
    # Windows' share window stands empty while it gathers the apps.
    r.rest(6)
    r.end(dict(en='Pick the app', ru='Выберите приложение'), shot=None)
    r.device.quiet_others(False)


def layouts(r):
    """Home's three styles, each with a server chosen and the VPN turned on in its own way."""
    r.press('serverSelection.change', rest=1.5)
    r.press(PROVIDER, rest=1.5)
    r.press(GERMANY, rest=3)
    r.device.film_wide(TABLE)
    r.begin()
    r.rest(4)
    r.tap('serverSelection.change', CLICK, stands=2.3)
    r.rest(2)
    r.tap('accessibility.close', CLICK)
    r.tap('navigation.settings', CLICK)
    r.tap('settings.homeStyle.list', CLICK, rest=2)
    r.tap('navigation.home', CLICK)
    r.rest(6)
    r.tap(NETHERLANDS, CLICK, stands=2.5)
    r.tap('', CLICK, place=PLAY, rest=1.5)
    r.find(CONNECTED)
    r.rest(6)
    r.tap('', CLICK, place=PLAY, stands=2.5)
    r.find(DISCONNECTED)
    r.rest(2)
    r.tap('navigation.settings', CLICK)
    r.tap('settings.homeStyle.table', CLICK, rest=2)
    r.rest(4)
    r.tap('navigation.home', CLICK)
    r.rest(6)
    r.tap(GERMANY, CLICK, stands=2.5)
    r.tap('connect.connect', CLICK)
    r.find('connect.disconnect')
    r.rest(6)
    r.tap('navigation.settings', CLICK, stands=2.5)
    r.tap('settings.homeStyle.button', CLICK)
    r.rest(4)
    r.tap('navigation.home', CLICK)
    r.end(DONE, shot=None)


GUIDES = {
    'connect': connect, 'kill-switch': kill_switch, 'change-server': change_server, 'keep-connected': keep_connected,
    'not-working': not_working, 'subscriptions': subscriptions, 'layouts': layouts, 'own-servers': own_servers,
    'logs': logs,
    'bypass': standard_guide('site', 'bank.example.com'), 'bypass-app': standard_guide('app', EDGE),
    'route-address': standard_guide('ip', '192.0.2.20'),
    'block-site': standard_guide('site', 'games.example.com', action='block'),
    'route-country': standard_guide('country', RUSSIA), 'block-ads': block_ads,
    'only-selected': standard_guide('app', EDGE, only=True),
    'only-site': standard_guide('site', 'work.example.com', only=True),
    'proxy': proxy, 'dns': dns, 'route-to-server': route_to_server, 'rules': rules,
    'rule-domain': advanced_guide('domain', 'library.example.org', 'direct'), 'rule-full': rule_full,
    'rule-regexp': advanced_guide('regexp', r'^track[0-9]+\.example\.org$', 'block'), 'rule-process': rule_process,
    'rule-geosite': advanced_guide('geosite', 'category-ads-all', 'block'),
    'rule-geoip': advanced_guide('geoip', 'de', 'direct'), 'route-chain': route_chain, 'rule-ip': rule_ip}


def make_take(name, language):
    folder = work / language / f'{name}-windows'
    marks = json.loads((folder / 'marks.json').read_text('utf8'))
    take(folder, with_words_of(GUIDES[name], marks, language), work.parent / 'takes', f'{name}-windows', language)


def film(device, name, language, folder):
    r = Recorder(device, language, folder)
    print(f'== {name} {language}', flush=True)
    try:
        GUIDES[name](r)
    finally:
        r.stop()
        device.film_wide(0)
    return r


def main():
    names = [a for a in sys.argv[1:] if a in GUIDES] or list(GUIDES)
    percent = int(os.environ.get('GUIDE_PERCENT', 150))
    failed = []
    for language in [a for a in sys.argv[1:] if a in LANGUAGES] or LANGUAGES:
        if '--take' in sys.argv:
            for name in names:
                make_take(name, language)
            continue
        device = WindowsMachine(work, PowerShell(), percent)
        device.use_language(language)
        device.start_provider(language)
        kept = f'added.{language}'
        if 'connect' in names or not device.has_data(kept):
            device.forget_everything()
            device.start_app()
            # The others start from where it ends, disconnected.
            r = film(device, 'connect', language, work / language / ('connect-windows' if 'connect' in names else 'before-windows'))
            r.press('connect.disconnect', rest=4)
            device.keep_data(kept)
            if 'connect' in names:
                make_take('connect', language)
        for name in names:
            if name == 'connect':
                continue
            try:
                device.bring_data(kept)
                device.start_app()
                film(device, name, language, work / language / f'{name}-windows')
                make_take(name, language)
            except Exception as error:
                failed.append(f'{name} {language}: {error}')
                print(failed[-1], flush=True)
                if (work / 'failed.png').exists():
                    (work / 'failed.png').replace(work / f'failed.{name}-windows.{language}.png')
    if failed:
        raise SystemExit('Not recorded:\n' + '\n'.join(failed))


main()
