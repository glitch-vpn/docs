"""Make full-frame WebP stills and seekable, silent films from Flutter walks.
studio.py WORK [tab ...]  (WORK/raw comes from screen_walk.py)
"""
import filecmp
import json
import re
from pathlib import Path
import subprocess
import sys
import tempfile
from PIL import Image, ImageDraw, ImageFont

from draw_elements import ROOT, MEDIA, gather
from elements import KNOWN, STEPS, control, device_of

RAW = Path(sys.argv[1]) / 'raw'
OUT = MEDIA.parent / 'studio'
OUT.mkdir(exist_ok=True)
INDEX = ROOT / 'hooks/scenes.json'
FPS = 30
SIZES = {'phone':(360,780),'windows':(744,730),'tv':(960,540)}
ROW_SWITCHES = {'inspector.share.hide','share.hide','send.hide', 'connection.ipv6', 'connection.udp', 'disabled.ipv6', 'connection.hotspot', 'startup.signIn', 'startup.start', 'startup.launch', 'killSwitch.signIn', 'killSwitch.on'}


def elements(tabs, out=MEDIA):
    targets = {}
    for tab in tabs:
        for step in STEPS[tab]:
            for entry in step:
                if not entry.startswith(('-', '@')):
                    device, name, _ = control(entry,tab)
                    targets.setdefault(device,set()).add(name)
    compact = RAW.parent / 'compact'
    for device,names in targets.items():
        # Only the controls taken in the compact pass use its dimensions.
        narrow = set()
        if device == 'windows':
            narrow = {key for key in names if key.startswith((
                'send.', 'settings.advanced', 'rule.', 'route.', 'target.', 'picker.',
                'downloads.proxy', 'downloads.server', 'updates.', 'connection.updates',
                'sub.', 'provider.delete', 'delete.delete', 'own.', 'edit.', 'providers.own',
                'start.', 'add.', 'standard.', 'kind.', 'wizard.', 'diagnostics.', 'report.',
                'about.diagnostics', 'dns.server', 'dns.adguard', 'dns.mark',
            ))}
        elif device == 'tv':
            narrow = names & {
                'routing.all', 'routing.split', 'settings.routing', 'split.app', 'split.before',
                'routing.ads', 'routing.adsOn', 'routing.mode', 'mode.selected', 'split.through',
            }
        KNOWN[device].update(gather(device,names-narrow,RAW/device,out))
        if narrow:
            KNOWN[device].update(gather(device,narrow,compact/device,out))


def save_elements(tabs):
    with tempfile.TemporaryDirectory(dir=MEDIA.parent) as folder:
        out = Path(folder)
        elements(tabs, out)
        for file in out.iterdir():
            # Shared controls may already be in use by a concurrent preview build.
            target = MEDIA / file.name
            if not target.exists() or not filecmp.cmp(file, target, shallow=False):
                file.replace(target)
    (ROOT/'hooks/elements.json').write_text(json.dumps(KNOWN,ensure_ascii=False,indent=1,sort_keys=True)+'\n','utf8',newline='\n')


def standard_sequence(page):
    navigation = [('routeHome','nav.settings','gear'), ('routeSettings','settings.routing','routing')]
    initial = 'standard.proxyAll.0.automatic'
    create = [*navigation, (initial,'standard.all standard.addRule','addRule')]
    if page == 'bypass':
        return [create, [('kinds','kind.site','site'), ('emptySite','wizard.bank'),
                         ('site','wizard.bank wizard.bypass wizard.add')],
                [('standard.proxyAll.1.automatic','standard.bankBypass')]]
    if page == 'bypass-app':
        return [create, [('kinds','kind.app','chooseApp.bypass'), ('apps.bypass','wizard.app'),
                         ('app.bypass','wizard.bypassApp')],
                [('app.bypass','wizard.addOne')], [('standard.appBypass','standard.appBypass')]]
    select = [*navigation, (initial,'standard.selected')]
    add = ('standard.directAll.0.automatic','standard.addRule','addSelected')
    if page == 'only-selected':
        return [select, [add, ('kinds.through','kind.app','chooseApp.through'), ('apps.through','wizard.app'),
                         ('app.through','wizard.throughApp')],
                [('app.through','wizard.addOne')], [('standard.appThrough','standard.appThrough')]]
    if page == 'only-site':
        return [select, [add, ('kinds.through','kind.site'), ('site.through','wizard.work')],
                [('site.through','wizard.through wizard.add')], [('standard.workThrough','standard.workThrough')]]
    if page == 'block-site':
        return [[*navigation, (initial,'standard.addRule','addRule')],
                [('kinds','kind.site','site'), ('site.games','wizard.games')],
                [('site.games','wizard.block'), ('site.block','wizard.add')],
                [('standard.gamesBlocked','standard.gamesBlocked')]]
    if page == 'block-ads':
        return [[*navigation, (initial,'standard.block')], [(initial,'standard.ads'), ('?geo.files','geo.refresh')],
                [('standard.adsOn','standard.adsOn')]]
    if page == 'route-country':
        return [create, [('kinds','kind.country','chooseCountry'), ('countries','wizard.country'),
                         ('country','wizard.bypass')],
                [('country','wizard.add')], [('standard.countryBypass','standard.countryBypass')]]
    if page == 'route-address':
        return [create, [('kinds','kind.address','ip'), ('wizard.address.empty','wizard.address'),
                         ('ip.address','wizard.address wizard.bypass wizard.add'), ('?ip.network','wizard.network')],
                [('standard.addressBypass','standard.addressBypass')]]


RULE_EXAMPLES = {
    'rule-process': 'process',
    'rule-app': 'app',
    'rule-geoip': 'germany',
    'rule-ip': 'range',
    'rule-geosite': 'adsList',
    'rule-regexp': 'pattern',
    'rules': 'playtest',
    'rule-full': 'catalog',
    'rule-domain': 'library',
}


def advanced_sequence(page, device):
    phone = device == 'phone'
    settings = ('settings','settings.advanced') if phone else ('general.window','settings.general settings.advanced')
    group = [('home','nav.settings'), settings, ('rules.advanced','advanced.routing','advancedRouting'),
             ('rules.groups','routing.myRules')]
    if phone:
        group.append(('rules.start','routing.section'))
    form = ('rules.start','routing.addRule','ruleForm')
    if page == 'route-to-server':
        return [group, [form, ('single.domain','rule.domain rule.value')],
                [('single.domain','rule.server'), ('single.target','rule.chooseServer'),
                 ('single.providers','target.provider'), ('target.servers','target.server'),
                 ('?target.servers','target.auto')],
                [('single.save','rule.add')], [('single.result','routing.rule')]]
    if page == 'route-chain':
        def hop(n):
            return [(f'chain.line{n}',f'route.line{n}'), (f'chain.providers{n}',f'route.provider{n}'),
                    (f'chain.servers{n}',f'route.server{n}')]
        return [group, [form, ('chain.domain','rule.domain rule.portal')],
                [('chain.domain','rule.server'), ('chain.target','rule.chooseServer'),
                 ('chain.providers','route.chain')],
                hop(1), [*hop(2), ('chain.ready','route.done')], [('chain.save','route.add')],
                [('chain.result','routing.chainRule')]]
    name = RULE_EXAMPLES[page]
    key = 'rule.' + name
    if page == 'rule-app':
        group.insert(3, ('rules.groups','routing.catchAllProxy'))
    if page == 'rule-ip':
        group[3:] = [('rules.groups','routing.catchAllDirect'), ('rules.direct','routing.myRules')]
        if phone:
            group.append(('rules.direct.start','routing.section'))
        form = ('rules.direct.start','routing.addRule','ruleForm.direct')
    fields = [form]
    if name in ('app','process'):
        fields.extend([('rule.empty',key), (key,'rule.choose')])
        if name == 'process':
            fields.append(('picker','picker.running'))
        fields.append(('picker' if phone else 'picker.running','picker.app'))
        action = (key+'.picked','rule.directApp' if phone else 'rule.blockProcess')
    else:
        if name != 'library':
            fields.append(('rule.direct.empty' if page == 'rule-ip' else 'rule.empty',key+'.type'))
        fields.append((key,'rule.domain '+key if name == 'library' else key))
        action = (key,key+'.action')
    return [group, fields, [action,(key+'.save',key+'.add')], [(key+'.result','routing.'+name)]]


# One list per chapter. A press names the frame, the controls it illustrates
# (target last), and optionally a captured transition or a different anchor.
def layout_sequence(device):
    desktop = device == 'windows'
    start = [('layout.button','layout.change'), ('layout.panel','layout.close' if desktop else 'layout.back')]
    def change(home, current, target):
        gear = 'table.settings' if current == 'table' else (
            'list.settings' if current == 'list' and not desktop else 'nav.settings')
        tab = 'settings.general ' if desktop else ''
        return [(home,gear), *([] if desktop else [('layout.settings','settings.interface')]),
                ('layout.from.'+current,tab+'style.'+target),
                ('layout.from.'+target,'nav.listHome' if target=='list' else 'nav.home')]
    listing = change('layout.button','button','list')
    choose = [('layout.choose','list.server'), ('layout.play','list.play'), ('layout.stop','list.stop')]
    finish = [('layout.finish','layout.result')]
    if not desktop:
        return [start, listing, choose, change('layout.play','list','button')+finish]
    listing += [('?layout.settings','general.theme'), ('?tv/layout.interface','interface.button')]
    return [start, listing, choose, change('layout.play','list','table'),
            [('table.select','table.server'), ('table.connect','table.connect'), ('table.disconnect','table.disconnect')],
            change('table.connect','table','button')+finish]


def notification_sequence(device):
    history = [('centre','centre.filter'), ('centre.options','centre.provider'),
               ('centre.filtered','centre.filtered')]
    if device == 'tv':
        start = [('pill','nav.settings'), ('notice.section','settings.notifications'), *history]
        settings = [('notice.settings','centre.settings')]
    else:
        start = [('bell','home.bell'), *history, ('?centre.filtered','centre.menu'),
                 ('?centre.menu','centre.clearAll')]
        settings = [('notices.read','nav.settings')]
        if device == 'phone':
            settings += [('notice.settings','settings.notifications'), ('?notifications','notifications.system')]
        else:
            settings.append(('general.window','settings.general'))
    return [start, [*settings, ('notifications','notices.announcements'),
                    ('?notices.manual','notices.manual'),
                    ('announcements.enabled','announcements.enabled'),
                    ('announcements.muted','announcements.muted')]]


def group_entry(device):
    settings = ('settings','settings.advanced') if device=='phone' else (
        'general.window','settings.general settings.advanced')
    return [('home','nav.settings'), settings, ('groups.advanced','groups.routing')]


def sequence(tab):
    device = device_of(tab)
    if tab == 'kill-switch':
        return [[('home','nav.settings'), ('settings','settings.connection'),
                 ('?connection','connection.vpn'), ('?killSwitch.continue','killSwitch.continue'),
                 ('connection','connection.killSwitch')],
                [('@always','')], [('@block','')], [('@check','')]]
    if tab == 'kill-switch-windows':
        return [[('home','nav.settings'), ('general.window','settings.connection'),
                 ('connection.window','connection.vpn')],
                [('connection.window','connection.killSwitch'), ('?startup.launch','killSwitch.signIn'),
                 ('confirm.window','killSwitch.turnOn')],
                [('keep','killSwitch.keep'), ('?keep','killSwitch.cancel'), ('startup.launch','killSwitch.signIn')],
                [('startup.launch','settings.connection'), ('?killSwitch.download','killSwitch.download'),
                 ('killSwitch.on','killSwitch.on'), ('connection.window','connection.killSwitch')]]
    if tab in ('layouts','layouts-windows'):
        return layout_sequence(device)
    if tab == 'disguise':
        return [[('disguise','disguise.camera disguise.weather'), ('disguise.home','disguise.server')],
                [('disguise.home','nav.settings'), ('disguise.settings','settings.interface'),
                 ('disguise','interface.disguise disguise.glitch'), ('disguise.confirm','disguise.switch'),
                 ('disguise.restored','restored.glitch')],
                [('disguise.restored','restored.camera'), ('disguise.again','restored.switch'),
                 ('disguise.changed','changed.camera')]]
    if tab in ('notifications','notifications-windows','notifications-tv'):
        return notification_sequence(device)
    if tab == 'keep-connected':
        return [[('home','nav.settings'), ('settings','settings.connection')],
                [('startup.before','startup.battery'), ('startup.ready','startup.unrestricted')],
                [('startup.ready','startup.start'), ('startup.access','startup.launch')],
                [('startup.access','startup.access'), ('startup.notify','startup.status'),
                 ('startup.allowed','startup.allowed')]]
    if tab == 'keep-connected-windows':
        return [[('off','nav.settings'), ('general.window','settings.general')],
                [('startup.signIn','startup.signIn'), ('startup.launch','startup.launch')],
                [('startup.both','startup.both'), ('?off','home.connect'), ('startup.connected','startup.connected')]]
    if tab == 'keep-connected-tv':
        return [[('pill','nav.settings'), ('startup.section','settings.connection')],
                [('startup.launch','startup.launch'), ('startup.start','startup.start'), ('startup.both','startup.both')],
                [('startup.access','startup.access'), ('startup.allowed','startup.allowed')]]
    if tab in ('proxy','proxy-windows'):
        windows = device == 'windows'
        select = [('home','nav.settings'), ('general.window' if windows else 'settings','settings.connection'),
                  ('connection.window','connection.systemProxy') if windows else ('connection','connection.local')]
        port = [('?proxy.port','proxy.port'), ('?proxy.portResult','proxy.portResult')]
        start = [('proxy.back','proxy.home'), ('proxy.off','proxy.start')]
        if windows:
            other = [('?connection.window','connection.local'), ('?proxy.running','proxy.running'),
                     ('?proxy.panel','proxy.copyUrl')]
            return [select, start + port + other + [('proxy.system','proxy.system')], [('@browser','')]]
        return [select, start, [('proxy.running','proxy.running'), *port, ('proxy.panel','proxy.copyUrl')],
                [('@app','')]]
    if tab == 'hotspot-windows':
        return [[('off','hotspot.home home.connect'), ('?connection.window','connection.vpn'), ('on','home.disconnect')],
                [('on','nav.settings'), ('general.window','settings.connection'), ('hotspot.off','connection.hotspot')],
                [('hotspot.enabled','hotspot.icon'), ('hotspot.running','hotspot.running'),
                 ('?hotspot.running','hotspot.block'), ('hotspot.running','hotspot.share')],
                [('hotspot.share','hotspot.password'), ('?hotspot.band','hotspot.band')],
                [('hotspot.share','hotspot.close'), ('?hotspot.blocked','hotspot.blocked'),
                 ('?hotspot.direct','hotspot.direct'), ('hotspot.devices','hotspot.final hotspot.devices')]]
    if tab == 'compatibility-tv':
        return [[('pill','nav.settings'), ('tls.section','settings.connection'),
                 ('connection.fingerprint','connection.fingerprint'), ('fingerprint','fingerprint.server')]]
    if tab in ('compatibility','compatibility-windows'):
        engine = [('home','nav.settings')]
        if device == 'windows':
            engine += [('general.window','settings.general settings.advanced'),
                       ('advanced.settings','advanced.engine engine.auto')]
        else:
            engine += [('settings','settings.advanced'), ('advanced.settings','advanced.connection'),
                       ('connection.engine','connection.engine'), ('engines','engine.missing engine.auto')]
        return [engine, [('advanced.settings','advanced.connection'),
                         ('connection.fingerprint','connection.fingerprint'), ('?tls.provider','tls.menu'),
                         ('?tls.menu','tls.details'), ('?tls.override','tls.override'), ('fingerprint','fingerprint.server')],
                [('advanced.settings','advanced.connection'), ('connection.ipv6','connection.ipv6'),
                 ('disabled.ipv6','disabled.ipv6'), ('connection.udp','connection.udp'), ('disabled.udp','disabled.udp')]]
    if tab in ('priority','priority-windows'):
        return [[*group_entry(device), ('?groups.list','groups.default'), ('groups.list','groups.mine'),
                 ('groups.mine','group.appliesTo'), ('applies','applies.all applies.selected'),
                 ('applies.one','applies.ticks')],
                [('group.move','group.move'), ('group.moved','group.moved')],
                [('group.moved','routing.preview'), ('group.preview','preview.server'),
                 ('preview.providers','preview.provider'), ('preview.servers','preview.germany'),
                 ('preview.result','preview.dns preview.else')]]
    if tab in ('profiles','profiles-windows'):
        return [[*group_entry(device), ('groups.list','groups.mine'), ('profile.export','group.menu'),
                 ('group.menu','menu.export'), ('?profile.geo','profile.geo'), ('?profile.files','profile.files profile.refresh'),
                 ('@save','')],
                [('profile.start','routing.newGroup'), ('profile.file','profile.file.name profile.file'),
                 ('?profile.link','profile.link'), ('profile.file.create','profile.file.create'),
                 ('profile.imported','profile.imported')],
                [('profile.imported','profile.again'), ('profile.copy','profile.copy.name profile.copy'),
                 ('profile.copy.create','profile.source profile.copy.create'),
                 ('profile.copied','profile.copied'), ('profile.applies','profile.applies')]]
    if tab == 'dns-tv':
        return [[('pill','nav.settings'), ('tv.proxyAll','settings.routing')],
                [('routing.dns','routing.dns'), ('dns','dns.adguard')], [('routing.chosen','routing.dnsChosen')]]
    if tab in ('dns','dns-windows'):
        return [[('routeHome','nav.settings','gear'), ('routeSettings','settings.routing','routing'),
                 ('dns.list.automatic','dns.server')],
                [('dns.list.automatic','dns.adguard'), ('?dns.group','dns.group'), ('?dns.fields','dns.fields'),
                 ('?dns.add','dns.add'), ('?dns.hosts','dns.hosts')], [('dns.list.adguard','dns.mark')]]
    if tab == 'connection-info-tv':
        return [[('info','nav.info'),('info.logs','info.card')]]
    if tab in ('connection-info','connection-info-windows'):
        wide,card = ('info.wide','info.strip') if device=='windows' else ('info.tablet','info.card')
        return [[('info.home','nav.info'), ('?'+wide,wide), ('info',card)]]
    if tab == 'inspector-tv':
        return [[('info','nav.info'), ('info.inspector','info.inspector'), ('inspector','inspector.start'),
                 ('inspector.recording','inspector.stop'), ('inspector.tabs','inspector.tabs'), ('inspector.row','request.rule')],
                [('inspector.all','inspector.all'), ('inspector.send','inspector.send'), ('inspector.send.hide','send.hide'),
                 ('inspector.address',''), ('phone/home','nav.settings'), ('phone/about.false','settings.receive','openReceiver'),
                 ('phone/receive','receive.address receive.code receive.connect'), ('phone/inspector.preview','receive.share')]]
    if tab in ('inspector','inspector-windows'):
        return [[('info.home','nav.info'), ('info','info.inspector'), ('inspector.previous','inspector.clear'),
                 ('inspector','inspector.start'), ('inspector.recording','inspector.stop')],
                [('inspector.stopped','inspector.search'), ('inspector.filtered','inspector.tabs'),
                 ('inspector.filtered','inspector.match'), ('inspector.row','request.rule')],
                [('inspector.filtered','inspector.share'), ('inspector.share','inspector.share.hide'),
                 ('inspector.hidden','inspector.share.share')]]
    if tab == 'logs-tv':
        return [[('info','nav.info'), ('info.logs','info.logs'), ('logs.empty','logs.info'), ('logs.enabled','logs.info')],
                [('logs.error','logs.off'), ('logs.off','logs.off'), ('logs.row','logs.match')],
                [('logs.send','logs.send'), ('logs.send.hide','send.hide'), ('logs.address','')],
                [('phone/home','nav.settings'), ('phone/about.false','settings.receive','openReceiver'),
                 ('phone/receive','receive.address receive.code receive.connect'), ('phone/logs.preview','receive.share')]]
    if tab in ('logs','logs-windows'):
        close = [('record','record.close')] if device=='windows' else []
        return [[('info.home','nav.info'), ('logs.info','info.logs'), ('logs','logs.clear'),
                 ('logs.empty','logs.info'), ('logs.enabled','logs.info')],
                [('logs.error','logs.off'), ('logs.off','logs.pause'), ('logs.paused','logs.search'),
                 ('?logs.paused','logs.resume'), ('logs.search','logs.match'), ('record','logs.message')],
                [*close, ('logs.search','logs.clearSearch'), ('logs.all','logs.share'), ('logs.share','share.hide')],
                [('logs.hidden',''), ('?logs.hidden','share.copy'), ('logs.hidden','share.share')]]
    if tab in ('tv', 'tv-windows'):
        start = [('qr','tv.qr'), ('?plus','home.add'), ('?empty','empty.add'), ('?ways','add.receive')]
        finish = [[('received','tv.add')], [('added','tv.summary tv.done'), ('arrived','tv.arrived')]]
        if tab == 'tv':
            return [start, [('phone/send','send.connect')],
                    [('phone/send.choose','send.subscription'), ('phone/send.ready','send.send')], *finish]
        return [start,
                [('windows/send.home','send.open'), ('windows/send.providers','send.menu'), ('windows/send.menu','send.command')],
                [('windows/send.address','send.address'), ('windows/send','send.code'), ('windows/send','send.connect')],
                [('windows/send.ready','send.send')], *finish]
    if tab.removesuffix('-windows') in ('route-to-server','route-chain',*RULE_EXAMPLES):
        return advanced_sequence(tab.removesuffix('-windows'), device)
    if tab in ('downloads','downloads-windows'):
        settings = ('settings','settings.advanced') if device=='phone' else (
            'general.window','settings.general settings.advanced')
        return [
            [('home','nav.settings'), settings],
            [('downloads.advanced','downloads.connection'), ('connection.advanced','connection.updates'),
             ('updates','updates.server'), ('updates.server','updates.choose'),
             ('updates.providers','updates.provider'), ('updates.servers','updates.germany'),
             ('?updates.servers','updates.auto'), ('downloads.selected','downloads.selected'),
             ('downloads.server','downloads.server'), ('updates','updates.proxy'), ('updates.proxy','updates.address')],
            [('downloads.proxy','downloads.proxy'), ('?downloads.server','downloads.server'), ('sub.updated','sub.stamp')]]
    if tab in ('subscriptions','subscriptions-windows'):
        start = ('sub.home','sub.open')
        extra = 'tablet' if device == 'phone' else 'table'
        finish = 'sub.stamp sub.close' if device == 'windows' else 'sub.stamp'
        return [
            [start, ('sub.providers','sub.provider'), ('?sub.providers','sub.all'),
             ('?all.list','all.list'), ('?all.'+extra,'all.'+extra),
             ('sub.update','sub.update'), ('sub.updated',finish)],
            [('sub.start','sub.plus','addPlan'), ('sub.paste','sub.paste'), ('sub.link','sub.link sub.add'),
             ('sub.added','sub.done')],
            [start, ('sub.both','sub.menu'), ('sub.menu','provider.delete'), ('sub.delete','delete.delete')]]
    if tab == 'subscriptions-tv':
        return [
            [('sub.tile.false','sub.tile'), ('sub.detailsMenu','provider.details')],
            [('sub.details.false','details.update'), ('sub.details.true',''), ('?all.tv','all.tv')],
            [('sub.tile.true','sub.tile'), ('sub.deleteMenu','provider.delete'), ('delete','delete.delete')]]
    if tab in ('own-servers','own-servers-windows'):
        choose = [('own.home.rename','own.open'), ('own.providers.rename','providers.own')]
        return [
            [('own.start','own.plus','addOwn'), ('own.paste','own.paste'), ('own.links','own.links own.add')],
            [*choose, ('own.list.rename','own.row.rename'), ('own.menu.rename','own.rename'), ('own.name','own.name')],
            [('own.list.edit','own.row.edit'), ('own.menu.edit','own.edit'), ('edit.old','edit.paste'), ('edit','edit.save')],
            [*choose, ('own.list.delete','own.row.delete'), ('own.menu.delete','own.delete'),
             ('own.confirm','own.confirm'), ('own.list.result','own.kept')]]
    if tab == 'own-servers-tv':
        return [
            [('plus','home.add'), ('?qr','tv.other'), ('?empty','empty.add'), ('import','add.file'),
             ('?manual','add.type'), ('file','add.add')],
            [('own.tile.false','home.own'), ('own.31.false','own.server'), ('own.renameMenu','own.rename'), ('own.name','own.save')],
            [('own.31.true','own.renamed'), ('own.editMenu','own.edit'), ('replace','replace.code'),
             ('?phone/own.providers.send','own.source')],
            [('phone/own.home.send','own.open'), ('phone/own.providers.send','own.source'), ('phone/own.list.send','own.row.send'),
             ('phone/own.menu.send','own.sendToTv'), ('phone/own.address','own.address own.code own.connect'), ('phone/own.send','own.send')],
            [('replaced','replace.save')],
            [('own.south','own.south'), ('own.deleteMenu','own.delete'), ('own.confirm','own.confirm'), ('own.result','own.kept')]]
    if tab in ('install', 'install-windows', 'install-tv'):
        system = [[('@file','')], [('@setup','')]]
        if device == 'tv':
            check = [('pill','nav.settings'), ('about','settings.about'), ('check','about.check')]
        else:
            prefix = 'settings' if device == 'phone' else 'about'
            check = [('on','nav.settings')]
            if device == 'windows':
                check.append(('settingsTabs','settings.about'))
            check += [('about.false',prefix+'.checkNow'), ('?about.true',prefix+'.whatsNew')]
        if device == 'windows':
            return [*system, [*check, ('offer','update.update'), ('on','home.disconnect')]]
        final = ('on','tv.connected' if device=='tv' else 'home.disconnect')
        return [*system, [*check,('update.update','update.update')],
                [('update.settings','update.settings'), ('?update.install','update.install'), final]]
    if tab == 'change-server-tv':
        return [[('auto',''), ('provider','home.provider')], [('server','servers.server'), ('?servers.auto','servers.auto')],
                [('chosen','home.server tv.connected')]]
    if tab in ('change-server','change-server-windows'):
        start = 'home.auto' if device=='phone' else 'home.change'
        return [[('auto',start), ('providers','providers.provider')],
                [('servers','servers.server'), ('switching','home.switching'), ('?servers','servers.auto')],
                [('chosen','home.server home.disconnect')]]
    if tab == 'not-working-tv':
        return [[('pill','nav.settings'), ('about','settings.about'), ('collect','about.diagnostics')],
                [('diagnostics','diagnostics.run'), ('report','report.send'), ('address','')],
                [('phone/home','nav.settings'), ('phone/about.false','settings.receive','openReceiver'),
                 ('phone/receive','receive.address receive.code receive.connect'), ('phone/preview','')]]
    if tab in ('not-working','not-working-windows'):
        navigation = ([('settingsTabs','settings.about'), ('about.false','about.diagnostics','openDiagnostics')]
                      if device == 'windows' else [('about.false','settings.diagnostics','openDiagnostics')])
        hand = 'report.save' if device == 'windows' else 'report.share'
        return [[('home','nav.settings'), *navigation], [('diagnostics','diagnostics.run')], [('report',hand)]]
    if tab=='connect-tv':
        return [[('off','tv.notConnected')],[('consent','tv.continue')],[('on','tv.connected')]]
    if tab == 'only-selected-tv':
        return [[('pill','nav.settings'), ('tv.proxyAll','settings.routing'),
                 ('routing.proxyAll','routing.mode'), ('mode.select','mode.selected')],
                [('tvSplit.directAll','routing.split'), ('pick.directAll','split.through split.before')],
                [('ticked.directAll','split.app')]]
    if tab == 'block-ads-tv':
        return [[('pill','nav.settings'), ('tv.proxyAll','settings.routing')],
                [('ads.off','routing.ads')], [('ads.on','routing.adsOn')]]
    if tab == 'bypass-tv':
        return [[('pill','nav.settings'), ('tv.proxyAll','settings.routing'), ('tvSplit','routing.all routing.split')],
                [('pick','split.bypass split.before')], [('ticked','split.app')]]
    page = tab.removesuffix('-windows')
    if page in ('bypass', 'bypass-app', 'only-selected', 'only-site', 'block-site', 'block-ads', 'route-country', 'route-address'):
        return standard_sequence(page)
    if tab not in ('connect','connect-windows'):
        raise ValueError(f'No storyboard for {tab}')
    return [[('first','start.paste','open')],
            [('paste','add.paste'),('typed','add.address add.add'),('added','add.done','done')],
            [('list','start.next','next1'),('style','start.button style.next','next2'),
             ('mode','start.standard start.done')],
            [('off','home.connect')] + ([('consent.continue','consent.continue')] if device=='phone' else []),
            *([[('notifications.continue','notifications.notNow notifications.continue')]] if device=='phone' else []),
            [('on','home.timer home.disconnect')]]


def frame_data(device, name, language, scheme):
    path = RAW/device/f'{name}.{language}.{scheme}.json'
    return json.loads(path.read_text('utf8'))


def system_note(tab, chapter, lang, scheme, size):
    """Use the guide's own headings where the OS owns the UI."""
    page = tab.removesuffix('-windows').removesuffix('-tv')
    guide = ROOT/'docs/guides'/(page + ('.ru.md' if lang=='ru' else '.md'))
    body = guide.read_text('utf8').split('<!-- film '+tab+' ',1)[1].split('<!-- /film -->',1)[0]
    step = body.split('    ### ')[chapter+1].split('???',1)[0]
    heading, _, words = step.partition('\n')
    if page == 'kill-switch':
        # Use Android's button names from the guide. Never simulate an OS dialog.
        names = re.findall(r'\*\*(.+?)\*\*',words)
        title = 'Android  /  VPN'
        first = body.split('    ### ')[2].split('???',1)[0]
        always = re.findall(r'\*\*(.+?)\*\*',first)[-1]
        if chapter == 1:
            heading = 'Glitch  →  ' + names[0]
            detail = always
        elif chapter == 2:
            heading, detail = names
        else:
            detail = always + '\n' + names[0]
    elif page == 'profiles':
        desktop = tab.endswith('-windows')
        title = 'Windows' if desktop else 'Android'
        detail = (('Выберите папку' if desktop else 'Отправьте или сохраните файл') if lang == 'ru'
                  else ('Pick a folder' if desktop else 'Share or save the file'))
    elif page == 'proxy':
        title = 'Windows' if tab.endswith('-windows') else 'Android'
        detail = ('Системный прокси' if lang == 'ru' else 'System proxy') if title == 'Windows' else 'HTTP  ·  127.0.0.1:10808'
    elif not chapter:
        title = 'GitHub  /  Assets'
        detail = {'install':'-arm64-v8a.apk', 'install-tv':'-armeabi-v7a.apk', 'install-windows':'.exe'}[tab]
        assert detail in words
    elif tab == 'install-windows':
        title = 'Windows'
        detail = ('Неизвестный издатель' if lang=='ru' else 'Unknown publisher')
        detail += '\n' + ('Сверьте источник и имя файла' if lang=='ru' else 'Check the source and file name')
        detail += '\n' + ('Запустить Glitch  →  Завершить' if lang=='ru' else 'Launch Glitch  →  Finish')
    else:
        title,detail = ('Android TV','USB  →  APK') if tab=='install-tv' else ('Android','APK  →  Glitch')
        detail += '\n' + ('Разрешить установку' if lang=='ru' else 'Allow installs')
    canvas = Image.new('RGB',size,'#161719' if scheme=='dark' else '#f6f6f3')
    ink = '#fffef5' if scheme=='dark' else '#191919'
    accent = '#ffc43d' if scheme=='dark' else '#77580b'
    draw = ImageDraw.Draw(canvas)
    scale = min(size)/360
    fonts = RAW.parent/'studio/assets/fonts'
    def line(text,y,face,height,color):
        font = ImageFont.truetype(str(fonts/face), round(scale*height))
        if draw.textlength(text,font=font) > size[0]*.89:
            raise ValueError(text)
        draw.text((size[0]/2,size[1]/2+y*scale),text,anchor='mm',font=font,fill=color)
    line(title,-68,'tektur/Tektur-Medium.ttf',17,accent)
    line(heading.strip(),-27,'fira_sans/FiraSans-Medium.ttf',17 if page == 'kill-switch' else 20,ink)
    for i,text in enumerate(detail.splitlines()):
        line(text,22+28*i,'fira_sans/FiraSans-Regular.ttf',19,ink)
    if page == 'kill-switch':
        return canvas, 'Android · ' + (detail if chapter == 1 else heading.strip())
    return canvas, title+' · '+detail.splitlines()[0]


def read_image(device,shot,lang,scheme):
    # Table opens in a wider desktop window.
    viewport = {'info.tablet': (1280, 800), 'info.wide': (1180, 730), 'all.tablet': (1280,800), 'all.table': (1180,730)}.get(shot, SIZES[device])
    if shot.startswith('table.') or shot == 'layout.from.table':
        viewport = (1180,730)
    size = tuple(round(v*(2 if device=='phone' else 1.5)) for v in viewport)
    with Image.open(RAW/device/f'_{shot}.{lang}.{scheme}.png') as im:
        assert im.size==size,(shot,im.size,size)
        return im.convert('RGB')


def focus(device,shot,control,transition,lang,scheme):
    if transition:
        x,y,w,h = frame_data(device,'_'+transition,lang,scheme)
        if transition in ('gear','routing'):
            return x-4,y-4,w+8,h+8
    data = frame_data(device,control,lang,scheme)
    x,y = data['left'],data['top']
    w,h = data['size']
    # Aim at a row's trailing checkbox, leaving the preceding label visible.
    if control == 'preview.server' and device == 'windows':
        x,w = x+w-92,92
    if control == 'dns.adguard' and device != 'tv':
        w = 44
    if control == 'wizard.app':
        x,y,w,h = x+w-36, y+h/2-8, 16, 16
    if control == 'wizard.addOne' and device == 'phone':
        x,w = x+w-96, 96
    if control.startswith('kind.') or control == 'wizard.country':
        y,w,h = y+h/2-8, 40, 16
    if control == 'standard.block':
        w = h
        y += 8
    if control in ('standard.ads','announcements.enabled','notices.manual'):
        x,w = x+w-64, 64
    if control in ROW_SWITCHES or (device == 'windows' and control == 'connection.killSwitch'):
        # Point across the row so the arrow cannot cover the switch above it.
        w = 66 if device == 'tv' else 52
        x = data['left'] + data['size'][0] - w
    if control=='wizard.bank':
        y += h-32
        h = 32
    if 'part' in data:
        dx,dy,w,h = data['part']
        x,y = x+dx,y+dy
    return x,y,w,h


def marked(src,box,scale,dark,phase=0,hit=0,*,side=False,under=False):
    # A solid gold pointer outside the control. Its tip touches the edge.
    x,y,w,h = box
    cx,cy = x+w/2,y+h/2
    below = under or y < 32
    edge = y+h if below else y
    direction = 1 if below else -1
    if not 0 < cx < src.width/scale or edge+direction*30 > src.height/scale or edge+direction*30 < 0:
        raise ValueError(box)
    # A pointer above a menu item would cover the preceding command.
    tip = x-5-10*phase if side else edge + direction*(2+10*phase)
    size = 1-.28*hit
    def point(a,b):
        if side:
            return round((tip-b*size)*scale),round((cy+a*size)*scale)
        return round((cx+a*size)*scale),round((tip+direction*b*size)*scale)
    image = src.copy()
    draw = ImageDraw.Draw(image,'RGBA')
    if hit:
        radius = scale*(6+19*hit)
        px,py = (x*scale,cy*scale) if side else (cx*scale,edge*scale)
        draw.ellipse((px-radius,py-radius,px+radius,py+radius),outline=(255,196,61,round(240*(1-hit))),width=round(scale*3))
    for outer,color in [(1,'#151515' if dark else '#ffffff'),(0,'#ffc43d' if dark else '#976f07')]:
        draw.polygon([point(-10-outer,14+outer),point(10+outer,14+outer),point(0,-outer)],fill=color)
    return image


def point_only(device, shot, controls):
    """Hold on a typed value or an existing selection without showing a press."""
    if shot == 'logs.enabled' or controls in (['logs.message'], ['share.share']):
        return True
    if device == 'tv' and shot in ('logs.off', 'logs.row'):
        return True
    if controls in (['request.rule'], ['inspector.tabs'], ['inspector.all']):
        return True
    if controls in (['killSwitch.signIn'], ['killSwitch.on'], ['connection.vpn']):
        return True
    if controls in (['dns.server'],['proxy.system'], ['hotspot.running']):
        return True
    if shot in ('centre.filtered','downloads.selected','downloads.server','downloads.proxy','updates.proxy'):
        return True
    if controls in (['disguise.server'], ['restored.glitch'], ['disguise.camera','disguise.weather']):
        return True
    if controls == ['startup.unrestricted']:
        return True
    if device != 'windows' and controls == ['startup.launch']:
        return True
    if not controls:
        return False
    if controls[-1] in ('routing.section','rule.value','rule.portal','routing.catchAllProxy',
                        'rule.catalog.action','rule.range.action'):
        return True
    return shot.startswith('rule.') and controls[-1] == shot and shot not in ('rule.app','rule.process')


def render(tab,lang,scheme,out):
    device = device_of(tab)
    scale = 2 if device=='phone' else 1.5
    ru,dark = lang=='ru',scheme=='dark'
    serial = 0
    book = []
    size = tuple(round(v*scale) for v in SIZES[device])
    def path(suffix):
        return out/f'{tab}{suffix}-{scheme}.{lang}.webp'
    if tab == 'layouts-windows':
        size = (1770,1095)
    output = out/f'{tab}-{scheme}.{lang}.mp4'
    command = ['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
               '-s',f'{size[0]}x{size[1]}','-framerate',str(FPS),'-i','-','-an','-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2','-c:v','libx264',
               '-threads','2','-preset','veryfast','-crf','16','-g','60','-pix_fmt','yuv420p','-movflags','+faststart',str(output)]
    frames = 0
    pair = None
    def emit(image,n=1):
        nonlocal frames
        if tab == 'layouts-windows' and image.width < size[0]:
            canvas = Image.new('RGB', size, '#151515' if dark else '#eeefef')
            canvas.paste(image, ((size[0]-image.width)//2, 0))
            image = canvas
        if image.size != size:
            # Keep the TV beside the sending or receiving device.
            canvas = pair.copy()
            sender = image.resize((round(image.width*size[1]/image.height),size[1]),Image.LANCZOS)
            canvas.paste(sender,(size[0]-sender.width,0))
            image = canvas
        pixels = image.tobytes()
        for _ in range(n):
            writer.stdin.write(pixels)
        frames += n
    timeline = sequence(tab)
    writer = subprocess.Popen(command,stdin=subprocess.PIPE)
    try:
        for i,chapter in enumerate(timeline):
            book.append([])
            for index,(shot,controls,*tail) in enumerate(chapter):
                alternative = shot.startswith('?')
                source,_,shot = shot.removeprefix('?').rpartition('/')
                device = source or device_of(tab)
                scale = 2 if device == 'phone' else 1.5
                controls = controls.split()
                note = None
                if shot.startswith('@'):
                    src,note = system_note(tab,i,lang,scheme,size)
                else:
                    src = read_image(device,shot,lang,scheme)
                action = tail[0] if tail else None
                result = i==len(timeline)-1 and index==len(chapter)-1
                address = shot in ('address', 'inspector.address', 'logs.address')
                if address or shot in ('replace','qr','send.choose','send.ready'):
                    pair = Image.new('RGB', size, '#121212' if dark else '#f5f5ef')
                    sender = 'windows' if tab == 'tv-windows' else 'phone'
                    width = size[0] - round(size[1]*SIZES[sender][0]/SIZES[sender][1])
                    tv = read_image('tv','peer.'+sender,lang,scheme) if source else src
                    if sender == 'windows':
                        # Keep the code legible beside the sender until the TV shows the peer.
                        x,y,w,h = focus('tv','qr','tv.qr',None,lang,scheme)
                        tv = tv.crop(tuple(round(v*1.5) for v in (x,y,x+w,y+h)))
                    else:
                        tv = tv.resize((width, round(width*tv.height/tv.width)), Image.LANCZOS)
                    pair.paste(tv, ((width-tv.width)//2, (size[1]-tv.height)//2))
                label = frame_data(device,controls[-1],lang,scheme)['word'] if controls else (
                    ('Адрес и код' if ru else 'Address and code') if address else
                    ('Отчёт' if ru else 'Report'))
                if shot=='logs.hidden' and not controls:
                    label = 'Предпросмотр' if ru else 'Preview'
                if controls in (['logs.match'],['logs.message']):
                    label = 'shop.example.org'
                if note:
                    label = note
                if shot == 'sub.details.true' or controls == ['sub.stamp']:
                    label = 'Обновлено · 13:04' if ru else 'Updated · 13:04'
                if shot.startswith('all.'):
                    layout = {'all.list': ('Список','List'), 'all.table': ('Таблица','Table'),
                              'all.tablet': ('Планшет','Tablet'), 'all.tv': ('Android TV','Android TV')}
                    label = layout[shot][not ru] + ' · ' + label
                if shot in ('downloads.server','downloads.proxy'):
                    label = frame_data(device,'updates.'+shot.split('.')[1],lang,scheme)['word']
                if shot == 'group.move':
                    label = ('Перетащите выше' if ru else 'Drag up') + ' · ' + label
                if shot == 'auto':
                    label = 'Вправо →' if ru else 'Right →'
                if shot.startswith('own.list.') and shot != 'own.list.result':
                    gesture = (('Правой кнопкой' if ru else 'Right-click') if device=='windows' else
                               ('Удерживайте' if ru else 'Touch and hold'))
                    label = gesture + ' · ' + label
                if source:
                    label = {'windows':'Windows · ', 'phone':'Android · ', 'tv':'Android TV · '}[source] + label
                if shot=='off' and device=='tv':
                    label = 'ОК' if ru else 'OK'
                book[-1].append(dict(id=serial,device=device,controls=controls,time=round(frames/FPS,3),label=label))
                if alternative:
                    book[-1][-1]['alternative'] = True
                    img = src
                    if (shot in ('dns.add','dns.group','profile.files','tls.provider','tls.menu','tls.override','geo.files','servers','sub.providers','target.servers','updates.servers','downloads.server')
                            or shot.startswith('all.') or controls[-1] in ('share.copy', 'logs.resume') or controls[-1] in ('notifications.system','notices.manual',
                                                                         'centre.menu','centre.clearAll')):
                        box = focus(device,shot,controls[-1],None,lang,scheme)
                        img = marked(src,box,scale,dark,side=shot=='centre.menu')
                elif point_only(device,shot,controls):
                    img = marked(src,focus(device,shot,controls[-1],None,lang,scheme),scale,dark,
                                 side=controls[-1] in ROW_SWITCHES)
                    emit(img,3*FPS if result else 2*FPS)
                elif result or not controls or shot in ('switching','replace','qr','startup.both') or controls in (['profile.imported'],['profile.copied'],['group.moved'],['applies.ticks'],['hotspot.password']) or (tab=='hotspot-windows' and controls==['home.disconnect']) or controls in (['layout.back'],['sub.stamp']):
                    img = src
                    emit(src,3*FPS if result else FPS if shot == 'switching' else 2*FPS)
                else:
                    box = focus(device,shot,controls[-1],action,lang,scheme)
                    side = (shot.startswith('own.menu.') or shot.endswith('Menu') or shot in ('sub.menu','send.menu','group.menu')
                            or controls[-1] in ROW_SWITCHES
                            or (device == 'windows' and controls[-1] == 'connection.killSwitch'))
                    under = controls[-1] in ('killSwitch.turnOn','killSwitch.keep')
                    img = marked(src,box,scale,dark,side=side,under=under)
                    emit(src,8)
                    for j in range(6):
                        emit(marked(src,box,scale,dark,(1-j/6)**3,side=side,under=under))
                    emit(img,35 if len(label)<18 else 48)
                    for j in range(7):
                        emit(marked(src,box,scale,dark,hit=(j+1)/7,side=side,under=under))
                    if shot == 'group.move':
                        for j in range(15):
                            emit(read_image(device,f'group.drag-{j}',lang,scheme),2)
                    if controls == ['routing.myRules'] and device == 'phone':
                        for j in range(11):
                            emit(read_image(device,f'{shot.removesuffix(".groups")}.scroll-{j}',lang,scheme))
                    if action:
                        for j in range(10):
                            emit(read_image(device,f'{action}-{j}',lang,scheme))
                        if action=='gear' and device=='phone':
                            for j in range(23):
                                emit(read_image(device,f'scroll-{j}',lang,scheme))
                img.save(path(f'-{serial}'),'WEBP',lossless=True,method=4)
                serial+=1
    finally:
        writer.stdin.close()
        if writer.wait():
            raise RuntimeError(output)
    print(output.name,round(frames/FPS,2),output.stat().st_size if output.exists() else '-',flush=True)
    return dict(seconds=round(frames/FPS,3),frames=book)


if __name__=='__main__':
    book = json.loads(INDEX.read_text('utf8')) if INDEX.exists() else {}
    tabs = [s for s in sys.argv[2:] if not s.startswith('--')] or list(book)
    if '--elements' in sys.argv:
        save_elements(tabs)
        sys.exit()
    for tab in tabs:
        with tempfile.TemporaryDirectory(dir=OUT.parent) as folder:
            out = Path(folder)
            for lang in ['ru','en']:
                for scheme in ['dark','light']:
                    data = render(tab,lang,scheme,out)
                    if scheme=='dark':
                        book.setdefault(tab,{})[lang]=data
                    assert book[tab][lang]==data
            for file in out.iterdir():
                file.replace(OUT/file.name)
            for lang,story in book[tab].items():
                count = sum(map(len,story['frames']))
                for scheme in ('dark','light'):
                    for old in OUT.glob(f'{tab}-[0-9]*-{scheme}.{lang}.webp'):
                        if int(old.name[len(tab)+1:].split('-')[0]) >= count:
                            old.unlink()
            INDEX.write_text(json.dumps(book,ensure_ascii=False,indent=1)+'\n','utf8',newline='\n')
