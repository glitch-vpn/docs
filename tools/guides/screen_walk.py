"""Capture the checked-out guide tests in a private copy of the app.

python tools/guides/screen_walk.py APP WORK [--compact] [--name PATTERN]
Use a clean WORK per batch. Both passes refresh the source, not the build cache.
"""
import argparse
import os
from pathlib import Path
import shutil
import subprocess


# Shared views need only one capture across all selected pages.
HOME = 'phone, home,|windows, settings, window,|tv, settings, about,'
ABOUT = HOME + '|about, up to date,|settings, the tabs,'
CONNECTION = ', connected,'


def standard_routes(examples, tv=''):
    tests = f'standard routing, (all through the VPN|{examples})'
    remote = f'|tv, routing, ({tv})' if tv else ''
    return HOME + '|' + tests + remote, 'windows, ' + tests + remote


def advanced_rules(example=None):
    full = 'phone, home,|windows, settings, window,|(phone|windows), routing,'
    narrow = 'windows, (settings, narrow,|routing,)'
    if example:
        full += f'|rules, {example},'
        narrow += f'|windows, rules, {example},'
    return full, narrow


RECEIVER = 'phone, (home|about, up to date),'
WALKS = {
    'logs': (RECEIVER + '|, the logs,', ''),
    'inspector': (RECEIVER + '|, the inspector,', ''),
    'connection-info': (', the connection (card|tablet),|, the connection strip,|tv, info,', ''),
    'dns': (HOME + '|, standard routing, (all through the VPN|DNS,)|tv, routing, DNS|groups, DNS,', 'tv, routing, DNS|windows, standard routing, DNS,'),
    'priority': ('phone, home,|windows, settings, window,|groups, priority ', 'windows, settings, narrow,'),
    'profiles': ('phone, home,|windows, settings, window,|groups, (the list|a new one|profile )', 'windows, settings, narrow,'),
    'compatibility': (HOME + '|, the (engines|protocols|fingerprint),|, protocol example ', 'windows, settings, narrow,'),
    'proxy': ('phone, home,|windows, settings, window,|, local proxy ', ''),
    'hotspot': ('windows, (settings, window,|the hotspot,|not connected,|connected,)', ''),
    'kill-switch': ('phone, (home|permissions),|windows, (settings, window|the kill switch (waits|holds)|a held update|starting with the system, launch),', ''),
    'keep-connected': (HOME + '|, staying connected,|windows, (starting with the system,|signed in,|not connected,)', ''),
    'notifications': (HOME + '|, the notices|, notices read,|, the announcements ', ''),
    'disguise': ('phone, home,|phone, the disguise,', ''),
    'layouts': ('phone, home,|windows, settings, window,|, layout ', ''),
    'route-to-server': advanced_rules(),
    'route-chain': advanced_rules('a chain of servers'),
    'rule-domain': advanced_rules('library'),
    'rule-full': advanced_rules('catalog'),
    'rules': advanced_rules('playtest'),
    'rule-regexp': advanced_rules('pattern'),
    'rule-geosite': advanced_rules('adsList'),
    'rule-ip': advanced_rules('range'),
    'rule-geoip': advanced_rules('germany'),
    'rule-app': advanced_rules('an app of its own'),
    'rule-process': advanced_rules('an app of its own'),
    'tv': ('send to the television,|tv, (adding from home|home with nothing in it|the ways to add|a subscription arrives),',
           'windows, send to the television,'),
    'connect': (', first run,|, not connected,|, permissions,|, the consent,|' + CONNECTION,
                'windows, first run,'),
    'bypass': standard_routes('bank goes past', 'proxyAll '),
    'bypass-app': standard_routes('other exceptions|app goes past', 'proxyAll '),
    'only-selected': standard_routes('other exceptions|selected only|app goes through', 'proxyAll |directAll '),
    'only-site': standard_routes('selected only|work goes through'),
    'block-site': standard_routes('other exceptions|blocked'),
    'block-ads': standard_routes('ads blocked|geo files', 'proxyAll |ads on,'),
    'route-country': standard_routes('other exceptions|country goes past'),
    'route-address': standard_routes('other exceptions|address goes past'),
    'not-working': (ABOUT + '|, diagnostics,|phone, receiving from the television,',
                    'windows, diagnostics,|windows, about, up to date,'),
    'install': (ABOUT + '|about, a version waits,|, an update,|' + CONNECTION, ''),
    'downloads': (
        'phone, home,|windows, settings, window,|, the downloads,|, downloads through |, update plan true,',
        'windows, (settings, narrow,|the downloads,|downloads through |update plan true,)',
    ),
    'subscriptions': (
        ', add plan,|, update plan |, all (list|tablet|table|providers),|, deleting a subscription,|tv, a subscription,',
        'windows, (add plan|update plan |deleting a subscription)',
    ),
    'own-servers': (
        'paste servers,|own servers,|tv, (adding from home|home with nothing in it|the ways to add|'
        'manual link|a server to delete|a replacement config|a subscription arrives),',
        'windows, (paste servers|own servers),',
    ),
    'change-server': ('the providers,|choosing a server,|the chosen server,|, switching,|' + CONNECTION, ''),
}


def stage_app(app, stage):
    for name in ('lib', 'assets', 'LICENSE', 'windows/runner/resources/app_icon.ico',
                 'test/support', 'test/guides', 'packages', '.dart_tool/package_config.json',
                 '.dart_tool/package_graph.json', '.flutter-plugins-dependencies', 'pubspec.yaml', 'pubspec.lock'):
        src, dst = app / name, stage / name
        if src.is_dir():
            shutil.copytree(src, dst, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns('.git', 'build', '.dart_tool', 'ephemeral'))
        else:
            dst.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(src, dst)

    # Hide DNS addresses only in the temporary copy.
    dns = stage / 'lib/features/settings/presentation/standard_dns_section.dart'
    code = dns.read_text('utf8')
    for address in ('1.1.1.1', '8.8.8.8', '9.9.9.9', '94.140.14.14'):
        if f"'{address}'" not in code:
            raise ValueError('Check the DNS sample list')
        code = code.replace(f"'{address}'", "'••••••••'")
    dns.write_text(code, 'utf8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('app', type=Path)
    parser.add_argument('work', type=Path)
    parser.add_argument('--compact', action='store_true')
    which = parser.add_mutually_exclusive_group()
    which.add_argument('--name', help='Custom Flutter test name pattern')
    which.add_argument('--guide', action='append', choices=WALKS, help='Repeat for a batch of guides')
    args = parser.parse_args()
    stage = args.work.resolve() / 'studio'
    raw = stage.parent / ('compact' if args.compact else 'raw')
    if stage.is_relative_to(args.app.resolve()) or args.app.resolve().is_relative_to(stage):
        parser.error('Use a separate staging directory outside the checkout')
    if not args.name:
        args.name = '|'.join(pattern for key in args.guide or WALKS
                             if (pattern := WALKS[key][args.compact]))
        if not args.name:
            return
    stage_app(args.app.resolve(), stage)
    command = [shutil.which('bash'), Path(os.environ['HEAVY']).resolve().as_posix(),
               'flutter', 'test', '--no-pub', '-r', 'expanded', '--concurrency=2',
               f'--dart-define=GUIDE_ELEMENTS={raw.as_posix()}',
               f'--dart-define=GUIDE_COMPACT={str(args.compact).lower()}']
    if args.name:
        command += ['--name', args.name]
    subprocess.run(command + ['test/guides'], cwd=stage, check=True)


if __name__ == '__main__':
    main()
