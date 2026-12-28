"""Reading view. A control may link to its full screen and a moment in a silent film."""
from html import escape
import json
from pathlib import Path
import re

from elements import KNOWN, SAID, STEPS, WORDS, SENTENCE, control, place, steps_of, device_of

ROOT = Path(__file__).parent
BOOK = json.loads((ROOT / 'scenes.json').read_text('utf8')) if (ROOT / 'scenes.json').exists() else {}
LABELS = {'phone': 'Android', 'windows': 'Windows', 'tv': 'Android TV'}


def icon(path):
    return f'<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="{path}"/></svg>'


def themed_link(markup):
    # Without scripting the system palette determines which of the two
    # ordinary links is visible. No hidden picture or movie is preloaded.
    light = markup.replace('-dark.', '-light.', 1).replace('<a ', '<a data-pale ', 1)
    return markup + '<noscript>' + light + '</noscript>'


def control_picture(device, name, facts, language):
    width, height = facts['size']
    part = facts.get('part')
    # The rail and the tabs need their neighbours. Keep the intended tab in
    # the centre of the viewport even if the complete strip is wider.
    style = f'--w:{width};--h:{height};--corner:{facts.get("corner",8)}px'
    if part:
        x, y, w, h = part
        style += f';--half:{w/2:.2f}px;--cx:{100*(x+w/2)/width:.3f}%;--cy:{100*(y+h/2)/height:.3f}%'
    # The URL in --shot is resolved where var() is used, in assets/reader.css.
    # Chrome can preload inline background images from every tab without JS.
    base = '../ru/' if language == 'ru' else '../'
    source = base + 'guides/media/elements/' + device + '-' + name.replace('.', '-')
    looks = ''.join(f'<span class="ink-{s}" style="--shot:url({source}-{s}.webp)"></span>'
                    for s in ('light', 'dark'))
    kind = name.replace('.', '-')
    mark = ''
    if part and name in ('home.bell', 'settings.general', 'settings.connection', 'advanced.connection', 'downloads.connection', 'logs.pause', 'logs.resume', 'logs.share', 'logs.clear', 'logs.clearSearch', 'record.close', 'inspector.clear', 'inspector.share', 'nav.info', 'nav.settings', 'hotspot.icon', 'proxy.home', 'hotspot.home', 'settings.routing', 'settings.about', 'own.plus', 'sub.plus', 'sub.menu', 'send.menu', 'sub.all', 'sub.update', 'sub.close'):
        mark = '<span class="locator"></span>'
    if part and name in ('own.rename', 'own.edit', 'own.sendToTv', 'send.command', 'own.delete', 'provider.details', 'provider.delete'):
        mark = '<span class="menu-locator"></span>'
    hint = SAID.get(f'{device}/{name}')
    a11y = f'role="img" aria-label="{hint[language == "ru"]}"' if hint else 'aria-hidden="true"'
    return (f'<span class="sample {device} {kind} {facts["shape"]}" style="{style}" {a11y}>'
            f'{looks}{mark}</span>')


def render(match, language):
    tab, body = match.groups()
    platform = {'tv': 'Android + TV', 'tv-windows': 'Windows + TV'}.get(tab, LABELS[device_of(tab)])
    ru = language == 'ru'
    def tr(en, russian):
        return russian if ru else en

    scenes = BOOK[tab][language]
    chapters = scenes['frames']
    base = '../media/studio/' + tab
    sections = steps_of(body)
    if len(sections) != len(STEPS[tab]) or len(sections) != len(chapters):
        raise ValueError(f'{tab}: steps, headings and film must agree')
    result = []
    seconds = round(scenes['seconds'])
    play = icon('M6 4v16l13-8Z')
    watch = themed_link(f'<a class="watch-cut" href="{base}-dark.mp4">{play}{tr("Video","Видео")} '
                        f'<span>{seconds//60}:{seconds%60:02}</span></a>')
    data = escape(json.dumps(chapters,ensure_ascii=False,separators=(',',':')))
    result.append(f'<div class="reel" data-search-exclude="true" data-seconds="{scenes["seconds"]}" '
                  f'data-frames="{data}">{watch}</div>')

    def strip(entries):
        slips = []
        by_scene = {(frame.get('device', device_of(tab)), key):j
                    for j, frame in enumerate(frames) for key in frame['controls']}
        for _, entry, found in entries:
            if not found:
                continue
            device, name, facts = found
            index = by_scene.get((device, name))
            if index is None:
                raise ValueError(f'{tab} has no screen for {name}')
            if not slips or slips[-1][0] != index or slips[-1][1] != device:
                slips.append((index,device,[]))
            slips[-1][2].append((name,facts))
        out = []
        for index, device, items in slips:
            samples = ''.join(control_picture(device, name, facts, language) for name,facts in items)
            frame = frames[index]
            labels = [facts['word'] for name,facts in items if name not in ('add.address','home.timer')]
            if frame['controls'] in (['downloads.server'], ['downloads.proxy'], ['sub.stamp']):
                labels = [frame['label']]
            hints = [SAID[f'{device}/{name}'][ru] for name,_ in items if f'{device}/{name}' in SAID]
            title = escape(' · '.join([tr('Full screen','Весь экран'),LABELS[device],*labels,*hints]))
            url = base + '-' + str(frame['id'])
            zoom = icon('M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5')
            out.append(themed_link(f'<a class="cut" href="{url}-dark.webp" data-frame="{frame["id"]}" title="{title}" '
                       f'aria-label="{title}">{samples}{zoom}</a>'))
        return '<span class="proof">' + ''.join(out) + '</span>' if out else ''

    def paragraph(m):
        text, first = m[1], m.start(1)
        rows, start = [], 0
        for end in [s.end() for s in SENTENCE.finditer(text)] + [len(text)]:
            mine = [one for one in placed if first+start <= one[0] < first+end]
            if not mine and end < len(text):
                continue
            visual = strip(mine)
            words = text[start:end]
            if visual or not rows:
                rows.append([words, visual])
            else:
                rows[-1][0] += words
            start = end
        return ''.join(f'<div class="beat"><p>{words}</p>{picture}</div>' for words,picture in rows)

    for i, section in enumerate(sections):
        frames = chapters[i]
        own, delim, tail = section.partition('<details')
        placed = place(own, tab, i, language)
        content = WORDS.sub(paragraph, own)
        if frames and not frames[0]['controls'] and (not STEPS[tab][i] or '@film' in STEPS[tab][i]):
            # A system step can link to its own text card outside Flutter.
            frame = frames[0]
            label = escape(frame['label'])
            url = f'{base}-{frame["id"]}-dark.webp'
            card = themed_link(f'<a class="cut" href="{url}" data-frame="{frame["id"]}">{label} ↗</a>')
            content = content.replace('</p></div>', f'</p><span class="proof">{card}</span></div>', 1)
        count = f'<span class="ordinal" aria-hidden="true">{i+1:02}</span>'
        content = re.sub('(<h3[^>]*>)',r'\1'+count,content, count=1)
        content = content.replace('</h3>',f'<span class="visually-hidden"> · {platform}</span></h3>',1)
        result.append(f'<section class="task" data-step="{i}">{content}{delim}{tail}</section>')
    body = ''.join(result)
    # A FAQ can be in another chapter than the screen it refers to.
    for i,step in enumerate(STEPS[tab]):
        for entry in step:
            if not entry.startswith('?'):
                continue
            device, key, _ = control(entry, tab)
            facts = KNOWN[device][key][language]
            frames = chapters[i]
            picture = strip([(0,entry,(device,key,facts))])
            word = '<strong>' + escape(facts['word'], quote=False) + '</strong>'
            answer = next((m for m in re.finditer(r'<details\b.*?</details>',body,re.S)
                           if word in m[0]), None)
            if not answer:
                raise ValueError(f'{tab}: no question for {key}')
            end = answer.end()-len('</details>')
            body = body[:end]+picture+body[end:]
    return f'<div class="walk" data-tab="{tab}">' + body + '</div>'


def illustrate(html, group, slug, language):
    if slug == 'not-working':
        html = html.replace('<table>', '<table class="checks">', 1)
        html = re.sub(r'<tr>\s*<td>(.*?)</td>',r'<tr><th scope="row">\1</th>',html,flags=re.S)
        title = re.search(r'<h2 id="report">([^<]+)',html)[1]
        html = html.replace('</h1>',f'</h1><a class="to-report" href="#report">{title} ↓</a>',1)
    def examples(match):
        links = []
        for example in match[1].split(','):
            tab, key = example.split()
            frame, = (frame for chapter in BOOK[tab][language]['frames'] for frame in chapter
                      if frame.get('alternative') and key in frame['controls'])
            device = frame['device']
            facts = KNOWN[device][key][language]
            sample = control_picture(device, key, facts, language)
            platform = LABELS[device] if key not in ('all.tablet', 'info.tablet') else ('Планшет' if language == 'ru' else 'Tablet')
            label = escape(platform + ' · ' + facts['word'])
            url = f'../media/studio/{tab}-{frame["id"]}-dark.webp'
            if key in ('info.tablet', 'info.wide'):
                layout = (('On a tablet', 'На планшете') if key == 'info.tablet'
                          else ('In a wide window', 'В широком окне'))
                link = themed_link(f'<a class="cut" href="{url}" data-frame="{frame["id"]}" '
                                   f'data-walk="{tab}" data-platform="{platform}">{layout[language=="ru"]} ↗</a>')
                return f'<span class="proof examples variation">{link}</span>'
            links.append(themed_link(
                f'<a class="cut" href="{url}" data-frame="{frame["id"]}" data-walk="{tab}" '
                f'data-platform="{escape(platform)}"><span>{label} ↗</span>{sample}</a>'))
        return '<span class="proof examples">' + ''.join(links) + '</span>'

    result = group.sub(lambda m:render(m,language), html)
    return re.sub(r'<!-- view ([a-zA-Z0-9., -]+) -->', examples, result)
