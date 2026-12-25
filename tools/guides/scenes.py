"""What each phone guide does. The recording starts at begin(); what stands before it is how the app got there.

A guide names the saved state it starts from: None is a first launch, 'added' an app with the subscription and the
permissions given. A tap is a step of the page and a row of the wide video's list: one action, with no other way beside it.
Taps in a row with the same words are one row.
"""
LINK = 'https://sub.example.com/u/3fK9wQ7t'
SECOND_LINK = 'https://sub.example.net/u/8hRm2LxV'

TAP = dict(en='Tap {}', ru='Нажмите {}')
TURN_ON = dict(en='Turn on {}', ru='Включите {}')
OPEN = dict(en='Open {}', ru='Откройте {}')
SCROLL = dict(en='Scroll down, tap {}', ru='Прокрутите вниз, нажмите {}')
SERVER = dict(en='Tap the server under the button', ru='Нажмите на сервер под кнопкой')
TO_PROVIDER = dict(en='Tap your provider', ru='Нажмите на провайдера')
TO_SERVER = dict(en='Tap a server', ru='Нажмите на сервер')
SITE_ADDRESS = dict(en="Type the site's address", ru='Введите адрес сайта')

PASTE = dict(en='Paste', ru='Вставить')
ALLOW = dict(en='Allow', ru='Разрешить')
GERMANY = dict(en='Germany', ru='Германия')
NETHERLANDS = dict(en='Netherlands', ru='Нидерланды')
PROVIDER = 'Example VPN'
# The servers a person adds alone.
NORTH, SOUTH = dict(en='North', ru='Север'), dict(en='South', ru='Юг')
WEST, OFFICE = dict(en='West', ru='Запад'), dict(en='Office', ru='Офис')
OWN = 'serverSelection.myOwnServers'


def own_links(lines, language):
    """[lines] are the provider's own of three servers, each here under a name of its own. The list has one server that is
    already there, one new and one that cannot be read."""
    north, south, west = (line.split('#')[0] + '#' + name[language] for line, name in zip(lines, (NORTH, SOUTH, WEST)))
    return dict(north=north, list='\n'.join((north, south, 'vless://broken-link')), west=west)


# Half the height of Home's button.
CONNECT = 100
# The triangle beside the bottom bar, which becomes a square.
PLAY = dict(en=(875, 1940), ru=(895, 1940))

GUIDES = {}


def guide(name, state='added'):
    def keep(steps):
        GUIDES[name] = (steps, state)
        return steps
    return keep


def copy_link(r, link):
    """Types the link into the app's own field and cuts it: the shell has no way to set the clipboard."""
    r.rest(1)
    r.press('addConfig.fieldPlaceholder', rest=1.5)
    x, y = r.find('addConfig.fieldPlaceholder')
    r.device.shell(f"input text '{link}'")
    r.find(link, seconds=8)
    r.device.shell(f'input swipe {x // 2} {y} {x // 2} {y} 900')
    if r.language == 'ru':
        # Android's longer Russian words push it behind the dots.
        r.press('Ещё', system=True, rest=1)
    for button in (dict(en='Select all', ru='Выбрать все'), dict(en='Cut', ru='Вырезать')):
        r.press(button, system=True, rest=1)


def connected(r):
    r.press('connect.connect')
    r.find('connect.disconnect')
    r.rest(4)


def open_routing(r):
    r.tap('navigation.settings', OPEN)
    r.tap('settings.routing.title', TAP)


def reconnect(r, words, shot='end'):
    r.tap('settings.routing.reconnect', TAP, rest=0.5, shot='reconnect')
    r.end(words, shot=shot)


@guide('connect', state=None)
def connect(r):
    r.press('onboarding.addServers.pasteLink')
    copy_link(r, LINK)
    r.device.start_app()
    r.find('onboarding.addServers.pasteLink')
    r.begin()
    r.say_first(dict(en="Copy your provider's link", ru='Скопируйте ссылку провайдера'))
    r.tap('onboarding.addServers.pasteLink', TAP, shot='start', side='above')
    r.tap(PASTE, TAP, closes_keyboard=True)
    r.tap('common.add', TAP)
    r.tap('common.done', TAP, rest=2, shot='added')
    r.tap('common.next', TAP, side='above')
    r.tap('common.next', TAP)
    r.tap('common.done', TAP)
    r.tap('connect.connect', TAP, rest=1.5, clear=CONNECT)
    r.tap('common.continue', TAP, rest=1.5)
    r.tap(dict(en='OK', ru='ОК'), TAP, system=True, rest=1.5, shot='consent')
    r.tap('common.continue', TAP, rest=1.5, shot='notifications')
    r.tap(ALLOW, TAP, system=True, rest=1, side='below', clear=200)
    r.find('connect.disconnect')
    r.end(dict(en='Connected', ru='Подключено'))


@guide('change-server')
def change_server(r):
    connected(r)
    r.begin()
    r.tap('serverSelection.auto.title', SERVER)
    r.tap(PROVIDER, TO_PROVIDER, shot='providers')
    r.tap(GERMANY, TO_SERVER, rest=2.5, shot='servers')
    r.find('connect.disconnect')
    # High over the dog: lower down it would cover the server's name.
    r.end(dict(en='You are on the new server', ru='Вы на новом сервере'), seconds=4, side='above', clear=740)


@guide('keep-connected')
def keep_connected(r):
    r.begin()
    r.tap('navigation.settings', OPEN)
    r.tap('settings.connectionSection', TAP, side='above')
    r.tap('settings.autostart.batteryUsage.title', TAP, scroll=True, shot='battery')
    r.tap(ALLOW, TAP, system=True, rest=1.5, shot='allow')
    r.tap('settings.autostart.title', TURN_ON, scroll=True)
    r.tap('settings.connectOnLaunch', TURN_ON)
    r.end(dict(en='The VPN comes back after a restart', ru='После перезагрузки VPN включится сам'))


@guide('not-working')
def not_working(r):
    r.begin()
    r.tap('navigation.settings', OPEN)
    r.tap('settings.about.collectDiagnostics', SCROLL, scroll=True)
    r.tap('diagnostics.run', TAP)
    r.find('common.save', seconds=60)
    r.rest(1)
    r.end(dict(en='Tap *Share* and send the file to your provider',
               ru='Нажмите *Поделиться* и отправьте файл провайдеру'), left=True, at='accessibility.share')


@guide('subscriptions')
def subscriptions(r):
    r.press('accessibility.add')
    copy_link(r, SECOND_LINK)
    r.device.start_app()
    r.find('connect.connect')
    r.begin()
    r.tap('serverSelection.auto.title', SERVER)
    r.tap(PROVIDER, TO_PROVIDER)
    r.tap('serverSelection.update', dict(
        en='Tap the round arrow to update it', ru='Нажмите на круглую стрелку, чтобы обновить'), shot='update')
    r.rest(2)
    r.device.press_back()
    r.tap('accessibility.add', dict(en='To add another one, tap *+*', ru='Чтобы добавить ещё одну, нажмите *+*'))
    r.tap(PASTE, TAP, closes_keyboard=True)
    r.tap('common.add', TAP)
    r.tap('common.done', TAP, rest=2)
    r.tap('serverSelection.auto.title', dict(en='To delete one, open the list', ru='Чтобы удалить, откройте список'))
    r.tap('accessibility.moreOptions', dict(
        en='Tap the three dots next to it', ru='Нажмите на три точки рядом с ней'), beside='Second VPN')
    r.tap('home.delete', TAP, shot='menu')
    r.tap('home.delete', TAP, rest=1.5)
    r.end(dict(en='Deleted', ru='Удалена'), seconds=2.5)


@guide('bypass')
def bypass(r):
    connected(r)
    r.begin()
    open_routing(r)
    r.tap('settings.routing.addRule', TAP, side='above')
    r.tap('settings.routing.entryKind.site', TAP, shot='kind', side='above')
    r.type('bank.example.com', SITE_ADDRESS)
    r.tap('common.add', TAP, shot='site', closes_keyboard=True)
    reconnect(r, dict(en='The site now opens without the VPN', ru='Сайт теперь открывается без VPN'))


@guide('only-selected')
def only_selected(r):
    connected(r)
    r.begin()
    open_routing(r)
    r.tap('settings.routing.mode.direct', TAP)
    r.tap('settings.routing.addRule', TAP, side='above')
    r.tap('settings.routing.entryKind.app', TAP)
    r.tap('Chrome', dict(en='Tick the app', ru='Отметьте приложение'), rest=2, shot='apps', side='above')
    r.tap(dict(en='Add 1', ru='Добавить 1'), TAP)
    reconnect(r, dict(en='Only Chrome uses the VPN', ru='VPN работает только в Chrome'))


@guide('kill-switch')
def kill_switch(r):
    connected(r)
    r.begin()
    r.tap('navigation.settings', OPEN)
    r.tap('settings.connectionSection', TAP, side='above')
    r.tap('settings.killSwitch.title', TAP, scroll=True, side='above')
    r.tap(dict(en='Settings', ru='Настройки'), dict(en='Tap the gear next to Glitch', ru='Нажмите на шестерёнку у Glitch'),
          system=True, shot='vpn')
    r.tap(dict(en='Always-on VPN', ru='Постоянная VPN'), TURN_ON, system=True)
    r.tap(dict(en='Block connections without VPN', ru='Блокировать соединения без VPN'), TURN_ON, system=True,
          shot='switches')
    r.tap(dict(en='Turn on', ru='Включить'), TAP, system=True)
    r.end(dict(en='No VPN, no internet', ru='Без VPN интернета нет'))
    # Android keeps this switch outside the app's own data.
    r.press(dict(en='Block connections without VPN', ru='Блокировать соединения без VPN'), system=True)
    r.press(dict(en='Always-on VPN', ru='Постоянная VPN'), system=True)


@guide('proxy')
def proxy(r):
    r.begin()
    r.tap('navigation.settings', OPEN)
    r.tap('settings.connectionSection', TAP, side='above')
    r.tap('proxy.mode.proxy', TAP, scroll=True)
    r.tap('navigation.home', dict(en='Go back to {}', ru='Вернитесь на экран {}'), shot='mode')
    r.tap('connect.connect', TAP, clear=CONNECT)
    r.tap('127.0.0.1:10808', dict(en='Tap the address', ru='Нажмите на адрес'), rest=2)
    r.tap('proxy.copyAsUrl', TAP, rest=1.5, shot='address')
    r.end(dict(en="Paste it into the program's proxy settings", ru='Вставьте его в настройки прокси программы'), left=True)


@guide('dns')
def dns(r):
    connected(r)
    r.begin()
    open_routing(r)
    r.tap('AdGuard', dict(en='Pick a DNS server', ru='Выберите DNS-сервер'), rest=1.5)
    reconnect(r, dict(en='This server now looks up site names', ru='Адреса сайтов теперь ищет этот сервер'))


def add_advanced_rule(r):
    r.tap('navigation.settings', OPEN)
    r.tap('settings.advancedSettings.title', TURN_ON)
    r.tap('settings.routing.title', TAP)
    r.tap('settings.routing.addRule', SCROLL, scroll=True)


@guide('rules')
def rules(r):
    connected(r)
    r.begin()
    add_advanced_rule(r)
    r.tap('settings.routing.ruleKind.keyword', dict(en='Pick the type', ru='Выберите тип'))
    r.type('ads', dict(en='Type the value', ru='Введите значение'), field='settings.routing.entityHint')
    r.tap('settings.routing.outcome.block', dict(en='Pick the action', ru='Выберите действие'), shot='rule',
          closes_keyboard=True)
    r.tap('common.add', TAP)
    reconnect(r, dict(en='Addresses with «ads» in them are blocked', ru='Адреса, где есть «ads», заблокированы'))


@guide('route-to-server')
def route_to_server(r):
    connected(r)
    r.begin()
    add_advanced_rule(r)
    r.type('video.example.com', SITE_ADDRESS, field='settings.routing.entityHint')
    r.tap('settings.routing.ruleOutcome.route', TAP, closes_keyboard=True)
    r.tap('settings.routing.route.chooseServer', TAP)
    r.tap(PROVIDER, TO_PROVIDER, rest=1.5, shot='route')
    r.tap(NETHERLANDS, TO_SERVER, rest=1.5)
    r.tap('common.add', TAP, shot='rule')
    reconnect(r, dict(en='This site goes through that server', ru='Этот сайт идёт через выбранный сервер'))


@guide('layouts')
def layouts(r):
    choose(r, GERMANY)
    r.begin()
    r.rest(4)
    r.tap(GERMANY, SERVER, stands=2.3)
    r.rest(2)
    r.back()
    open_home_style(r)
    r.tap('settings.homeStyle.list', TAP)
    r.tap('navigation.home', TAP)
    r.rest(6)
    r.tap(NETHERLANDS, TO_SERVER, stands=2.5)
    r.tap('connect.connect', TAP, place=PLAY[r.language], rest=1.5)
    r.find(dict(en='Connected', ru='Подключено'))
    r.rest(6)
    r.tap('connect.disconnect', TAP, place=PLAY[r.language], stands=2.5)
    r.find(dict(en='Not connected', ru='Не подключено'))
    r.rest(2)
    open_home_style(r)
    r.tap('settings.homeStyle.button', TAP)
    r.tap('navigation.home', TAP)
    r.end(dict(en='Done', ru='Готово'))


def choose(r, server):
    r.press('serverSelection.auto.title', rest=1.5)
    r.press(PROVIDER, rest=1.5)
    r.press(server, rest=3)


def open_home_style(r):
    r.tap('navigation.settings', OPEN)
    r.tap('settings.interfaceSection', TAP)
    r.tap('settings.homeStyle.title', TAP, rest=1.5)


# The routing guides. Each starts connected; those of the advanced settings, with these already on.

VALUE = dict(en='Type the value', ru='Введите значение')
# While a geo database comes down: a reconnect before it is there is refused.
GEO = 6
RUSSIA = dict(en='Russia', ru='Россия')
SAVED = dict(en='The rule is on', ru='Правило работает')


def reconnect_to_see(r):
    """The saved rule stands behind the bottom bar until the page is moved."""
    r.tap('settings.routing.reconnect', TAP, rest=0.5)
    r.rest(3)
    r.swipe_up()
    r.end(SAVED)


def standard_rule(r, kind):
    r.tap('settings.routing.addRule', TAP, side='above')
    r.tap(f'settings.routing.entryKind.{kind}', TAP, side='above')


def pick_chrome(r):
    r.tap('Chrome', TAP, rest=2)
    r.tap(dict(en='Add 1', ru='Добавить 1'), TAP)


@guide('bypass-app')
def bypass_app(r):
    connected(r)
    r.begin()
    open_routing(r)
    standard_rule(r, 'app')
    pick_chrome(r)
    reconnect(r, SAVED)


@guide('route-address')
def route_address(r):
    connected(r)
    r.begin()
    open_routing(r)
    standard_rule(r, 'ip')
    r.type('192.0.2.20', VALUE)
    r.tap('common.add', TAP, closes_keyboard=True)
    reconnect(r, SAVED)


@guide('block-site')
def block_site(r):
    connected(r)
    r.begin()
    open_routing(r)
    standard_rule(r, 'site')
    r.type('games.example.com', VALUE)
    r.tap('settings.routing.list.block', TAP)
    r.tap('common.add', TAP, closes_keyboard=True)
    reconnect(r, SAVED)


@guide('route-country')
def route_country(r):
    connected(r)
    r.begin()
    open_routing(r)
    standard_rule(r, 'country')
    r.tap(RUSSIA, TAP, rest=1.5)
    r.tap('common.add', TAP)
    r.rest(GEO)
    reconnect(r, SAVED)


@guide('block-ads')
def block_ads(r):
    connected(r)
    r.begin()
    open_routing(r)
    r.tap('settings.routing.adsPreset', TURN_ON)
    r.rest(GEO)
    reconnect(r, SAVED)


@guide('only-site')
def only_site(r):
    connected(r)
    r.begin()
    open_routing(r)
    r.tap('settings.routing.mode.direct', TAP)
    standard_rule(r, 'site')
    r.type('work.example.com', VALUE)
    r.tap('common.add', TAP, closes_keyboard=True)
    reconnect(r, SAVED)


def with_advanced_settings(r):
    connected(r)
    r.press('navigation.settings', rest=1.5)
    r.press('settings.advancedSettings.title', rest=1.5)
    r.press('navigation.home', rest=2)


def advanced_rule(r, kind, value=None, action=None):
    """A rule from Add to Reconnect: domain and Proxy are chosen in a new one already."""
    r.tap('settings.routing.addRule', SCROLL, scroll=True)
    if kind != 'domain':
        r.tap(f'settings.routing.ruleKind.{kind}', TAP)
    if value:
        r.type(value, VALUE, field='settings.routing.entityHint')
    if action:
        r.tap(f'settings.routing.outcome.{action}', TAP, closes_keyboard=True)
    r.tap('common.add', TAP, closes_keyboard=not action)
    if kind.startswith('geo'):
        r.rest(GEO)
    reconnect_to_see(r)


def advanced_guide(name, kind, value, action=None):
    @guide(name)
    def steps(r):
        with_advanced_settings(r)
        r.begin()
        open_routing(r)
        advanced_rule(r, kind, value, action)


advanced_guide('rule-domain', 'domain', 'library.example.org', 'direct')
advanced_guide('rule-regexp', 'regexp', r'^track[0-9]+\.example\.org$', 'block')
advanced_guide('rule-geosite', 'geosite', 'category-ads-all', 'block')
advanced_guide('rule-geoip', 'geoip', 'de', 'direct')


@guide('rule-full')
def rule_full(r):
    """The exception to a rule for the whole domain, which is there before."""
    with_advanced_settings(r)
    r.press('navigation.settings', rest=1.5)
    r.press('settings.routing.title', rest=1.5)
    r.scroll_to('settings.routing.addRule')
    r.press('settings.routing.addRule', rest=1.5)
    r.fill('library.example.org', 'settings.routing.entityHint')
    r.press('settings.routing.outcome.direct', rest=1.5)
    r.press('common.add', rest=2)
    r.press('settings.routing.reconnect', rest=5)
    r.device.press_back()
    r.rest(1)
    r.press('navigation.home', rest=2)
    r.begin()
    open_routing(r)
    advanced_rule(r, 'full', 'catalog.library.example.org')


@guide('rule-app')
def rule_app(r):
    with_advanced_settings(r)
    r.begin()
    open_routing(r)
    r.tap('settings.routing.addRule', SCROLL, scroll=True)
    r.tap('settings.routing.ruleKind.app', TAP)
    r.tap('settings.routing.chooseApps', TAP)
    r.tap('Chrome', TAP, rest=2, closes_keyboard=True)
    r.tap('settings.routing.outcome.direct', TAP)
    r.tap('common.add', TAP)
    reconnect_to_see(r)


@guide('route-chain')
def route_chain(r):
    with_advanced_settings(r)
    r.begin()
    open_routing(r)
    r.tap('settings.routing.addRule', SCROLL, scroll=True)
    r.type('portal.example.org', SITE_ADDRESS, field='settings.routing.entityHint')
    r.tap('settings.routing.ruleOutcome.route', TAP, closes_keyboard=True)
    r.tap('settings.routing.route.chooseServer', TAP)
    r.tap('settings.routing.route.chain', TAP)
    for server, line in ((GERMANY, 0), (NETHERLANDS, -1)):
        r.tap('settings.routing.route.chooseServer', TAP, which=line)
        r.tap(PROVIDER, TO_PROVIDER, rest=1.5)
        r.tap(server, TO_SERVER, rest=1.5)
    r.tap('common.done', TAP)
    r.tap('common.add', TAP)
    reconnect_to_see(r)


@guide('rule-ip')
def rule_ip(r):
    with_advanced_settings(r)
    r.begin()
    open_routing(r)
    r.tap('settings.routing.ruleOutcome.direct', TAP)
    advanced_rule(r, 'ip', '198.51.100.0/24')


ADDED = dict(en='What came of each link', ru='Что вышло с каждой ссылкой')


def open_own_servers(r):
    r.tap('serverSelection.auto.title', SERVER)
    r.tap(OWN, TO_PROVIDER, rest=1.5)


@guide('own-servers')
def own_servers(r):
    """One server is there before, so the list that is added has one of each kind."""
    r.device.copy_own('north', r.language)
    r.press('accessibility.add')
    r.press(PASTE)
    r.press('common.add', rest=2)
    r.device.copy_own('list', r.language)
    r.device.start_app()
    r.begin()
    r.tap('accessibility.add', TAP)
    r.tap(PASTE, TAP, closes_keyboard=True)
    r.tap('common.add', TAP, rest=2.5)
    r.look(ADDED, seconds=6, stands=2.5)
    # Until the notice over the page is gone.
    r.rest(14)
    r.device.copy_own('west', r.language)
    open_own_servers(r)
    r.tap(NORTH, TAP, menu=True)
    r.tap('home.rename', TAP, rest=1.5)
    r.type(OFFICE[r.language], VALUE)
    r.enter()
    r.rest(2)
    r.tap(OFFICE, TAP, menu=True, rest=2)
    r.tap('serverSelection.serverMenu.editConfig', TAP, rest=1.5)
    r.tap(PASTE, TAP, rest=2, closes_keyboard=True)
    r.tap('common.save', TAP, rest=2)
    r.rest(2)
    open_own_servers(r)
    r.tap(SOUTH, TAP, menu=True)
    r.tap('home.delete', TAP, rest=1.5)
    r.tap('home.delete', TAP, rest=2)
    r.end(dict(en='Deleted', ru='Удалён'), shot=None)


# What the search of the log is given: a part of the site's name.
SOUGHT = 'shop'


@guide('logs')
def logs(r):
    """Some earlier lines are there to be cleared."""
    connected(r)
    r.device.quiet_others()
    r.press('navigation.info')
    r.press('logs.title')
    r.press('logs.levels.info', which=0)
    r.device.fail_once()
    r.press('logs.levels.off', rest=1.5)
    r.device.press_back()
    r.rest(1.5)
    r.press('navigation.home', rest=2)
    r.begin()
    r.tap('navigation.info', OPEN)
    r.tap('logs.title', TAP)
    r.tap('stream.clear', TAP, rest=1.5)
    r.tap('logs.levels.info', TAP, which=0)
    r.device.fail_once()
    r.rest(2)
    r.tap('logs.levels.off', TAP, stands=2.5)
    r.tap('stream.pause', TAP)
    r.tap('logs.search', TAP)
    r.fill(SOUGHT)
    r.rest(3)
    r.tap('', TAP, place=r.device.place_containing('sniffed domain'), rest=1.5)
    r.look(dict(en='The whole line', ru='Строка целиком'), seconds=4, stands=2.5)
    r.back()
    r.tap('stream.clear', TAP, rest=1.5)
    r.tap('accessibility.share', TAP, rest=1.5)
    r.tap('shareSheet.hideAppNames', TAP, rest=1.5)
    r.look(dict(en='What the file holds', ru='Что будет в файле'), seconds=5, stands=2.5)
    r.tap('serverSelection.share', TAP)
    r.end(dict(en='Pick the app', ru='Выберите приложение'), shot=None)
