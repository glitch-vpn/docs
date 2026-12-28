"""Puts pictures of the app's controls under the sentences that name them, wherever a guide is told in words.

steps.json says by hand which controls stand at which step, one list for both languages. A guide's tab goes by the name
of its film, for example connect, connect-windows, connect-tv. elements.json, written by
tools/guides/studio.py WORK --elements, says what each control is called and how large it is.

A step's list follows the order of its words, or of the screen where the two languages name two controls the other way round:
  start.paste            the control whose name the step has in bold, in italics or as code
  phone/send.connect     the same, on another device than the tab's own
  ~add.address           a control the text does not name; it goes with the sentence of the one after it
  ~~inspector.clear      an icon in the sentence just before the next named control
  +home.bell             an icon described in the first sentence
  ^sub.stamp             the result under the last sentence of the step
  !all.list              a standalone still linked outside the tabs by a view marker
  ?servers.auto          a control in a question, available as a separate still
  @film                  the step names a system prompt outside the app
  -Action / Действие     the step has this in bold and needs no picture of it
"""
from html import escape
import json
from pathlib import Path
import re

HERE = Path(__file__).parent
DEVICES = ('phone', 'windows', 'tv')
SCHEMES = ('dark', 'light')
STEPS = json.loads((HERE / 'steps.json').read_text('utf8'))
KNOWN = json.loads((HERE / 'elements.json').read_text('utf8'))
# What a picture says that the word beside it does not.
SAID = {
    'phone/inspector.clear': ('Bin at the top right', 'Корзина вверху справа'),
    'windows/inspector.clear': ('Bin beside Share', 'Корзина рядом с кнопкой отправки'),
    'phone/inspector.share': ('Share to the right of the bin', 'Кнопка отправки справа от корзины'),
    'windows/inspector.share': ('Share to the right of the bin', 'Кнопка отправки справа от корзины'),
    'phone/nav.info': ('Two arrows in the bottom bar', 'Две стрелки в нижней панели'),
    'windows/nav.info': ('Two arrows on the left', 'Две стрелки слева'),
    'phone/nav.settings': ('Gear in the bar at the bottom', 'Шестерёнка в нижней панели'),
    'windows/nav.settings': ('Gear on the left edge of the window', 'Шестерёнка у левого края окна'),
    'phone/home.connect': ('The large dog in goggles', 'Большая собака в очках'),
    'windows/home.connect': ('The large dog in goggles', 'Большая собака в очках'),
}
WORDS = re.compile('<p>(.*?)</p>', re.S)
SENTENCE = re.compile(r'[.!?](?:</\w+>)*\s+(?=[A-ZА-ЯЁ<«])')


def device_of(tab):
    return 'tv' if tab in ('tv', 'tv-windows') or tab.endswith('-tv') else 'windows' if tab.endswith('-windows') else 'phone'


def control(entry, tab):
    """The device and the name of an entry's control, and whether the text names it."""
    device, _, name = entry.lstrip('~?!^+').rpartition('/')
    return device or device_of(tab), name, not entry.startswith(('~','?','!','^','+'))


def place(text, tab, step, language):
    """Where in [text] each entry of the step stands."""
    placed, waiting, at, system = [], [], 0, False
    for entry in STEPS[tab][step]:
        if entry == '@film':
            system = True
        elif not entry.startswith(('-', '?', '!')):
            device, name, named = control(entry, tab)
            told = KNOWN.get(device, {}).get(name, {}).get(language)
            if not told:
                raise ValueError(f'{tab}, step {step+1}: {device}/{name} is not drawn, run tools/guides/studio.py WORK --elements')
            if entry.startswith('+'):
                placed.append((WORDS.search(text).start(1), entry, (device, name, told)))
                continue
            if entry.startswith('^'):
                last = list(WORDS.finditer(text))[-1]
                placed.append((last.end(1)-1, entry, (device, name, told)))
                continue
            waiting.append((entry, (device, name, told)))
            if not named:
                continue
            word = re.escape(escape(told['word'], quote=False))
            taken = {start for start, *_ in placed}
            matches = [match for match in re.finditer(rf'<(strong|em|code)[^>]*>{word}</\1>', text)
                       if match.start() not in taken]
            if not matches:
                raise ValueError(f'{tab}.{language}, step {step+1}: «{told["word"]}» of {device}/{name} is not in the text')
            # A language may name two controls the other way round: the list's order is the screen's then.
            match = next((match for match in matches if match.start() >= at), matches[0])
            for one in waiting:
                position = match.start()
                if one[0].startswith('~~'):
                    previous = list(SENTENCE.finditer(text, at, position + 1))
                    if not previous:
                        raise ValueError(f'{tab}: no preceding sentence for {one[0]}')
                    position = previous[-1].start()
                placed.append((position, *one))
            waiting, at = [], max(at, match.end())
    placed += [(at-1 if at else WORDS.search(text).start(1), *one) for one in waiting]
    if system:
        # After the last name that is none of the app's.
        ours = {start for start, *_ in placed}
        others = [match.start() for match in re.finditer('<strong', text) if match.start() not in ours]
        if not others:
            raise ValueError(f'{tab}.{language}, step {step+1}: @film, and every name in the text is the app\'s')
        placed.append((others[-1], '@film', None))
        placed.sort(key=lambda one: one[0])
    return placed


def steps_of(html):
    """A group's headings, each with what follows it."""
    return [part for part in re.split(r'(?=<h3[ >])', html.strip()) if part]
