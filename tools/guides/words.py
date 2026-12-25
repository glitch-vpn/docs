"""The app's own labels, read from its translations, so a caption never names a button the app does not have."""
import functools
import json
import os
import pathlib

LANGUAGES = ('en', 'ru')


def app():
    return pathlib.Path(os.environ['GUIDE_APP'])


@functools.cache
def translations(language):
    return json.loads((app() / 'lib/i18n' / f'{language}.i18n.json').read_text('utf8'))


def label(key, language):
    value = translations(language)
    for part in key.split('.'):
        value = value[part]
    return value.replace('@:appName', translations(language)['appName'])
