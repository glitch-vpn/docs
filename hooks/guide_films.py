"""Enhance a marked group of Markdown headings with a local, optional film."""
from html import escape
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).parent))
from elements import steps_of, tell, tell_group, tell_tabs  # noqa: E402

CUES = Path(__file__).parent / 'films'
MEDIA = CUES.parents[1] / 'docs/guides/media'
GROUP = re.compile(r'<!-- film ([a-z0-9-]+) ([0-9 ]+?)( pending)? -->(.*?)<!-- /film -->',re.S)
ICONS = {
    'left':'m15 6-6 6 6 6', 'right':'m9 6 6 6-6 6', 'down':'m6 9 6 6 6-6',
    'play':'M6 3v18l15-9z', 'pause':'M8 5v14m8-14v14',
    'replay':'M3 4v6h6M3 10a9 9 0 1 1 2 8',
    'full':'M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6'
}


def icon(name):
    return f'<svg aria-hidden="true" class="symbol {name}" viewBox="0 0 24 24"><path d="{ICONS[name]}"/></svg>'


def on_page_content(html, page, config, files):
    # Separate adjacent device names in Material's plain-text search snippets.
    html = html.replace('</label><label for="__tabbed_', '</label> <label for="__tabbed_')
    ru = page.file.src_uri.endswith('.ru.md') or page.url.startswith('ru/') or config.theme['language'] == 'ru'
    language = 'ru' if ru else 'en'
    if '<!-- film ' not in html:
        return tell_tabs(html, Path(page.file.src_uri).name.split('.')[0], language)

    def word(en, russian):
        return russian if ru else en

    def button(kind, name, content):
        return f'<button type="button" class="{kind}" title="{name}" aria-label="{name}">{content}</button>'

    def render(match):
        name, boundaries, pending, body = match.groups()
        cue_file = CUES / f'{name}.{language}.json'
        if pending or not cue_file.exists() or not (MEDIA / f'{name}.{language}.mp4').exists():
            return tell_group(body, name, language)
        data = json.loads(cue_file.read_text('utf8'))
        chapters = data['chapters']
        sections = steps_of(body)
        if [c['start'] for c in chapters] != list(map(int,boundaries.split())) or len(sections)!=len(chapters):
            raise ValueError(f'Check chapter boundaries in {name}.{language}')
        width, height, duration = data['width'], data['height'], data['length']
        wide = ' wide' if width >= height else ''
        device = ('pair' if data.get('pair') else 'television' if name.endswith('-tv')
                  else 'window' if name.endswith('-windows') else 'phone')
        platform = {'phone': 'Android', 'window': 'Windows', 'television': 'Android TV',
                    'pair': 'Windows + TV' if name.endswith('-windows') else 'Android + TV'}[device]
        base = f'../media/{name}'
        title = escape(page.title,quote=True) + word('. Silent video. Steps follow.', '. Видео без звука. Шаги в тексте.')
        parts = []
        for i, (chapter, section) in enumerate(zip(chapters,sections)):
            section = tell(section, name, i, language)
            # Search and heading lists lose the surrounding device tab.
            section = section.replace('</h3>', f'<span class="step-platform"> · {platform}</span></h3>', 1)
            point = ''
            if 'point' in chapter:
                x,y = chapter['point']
                point = f'data-x="{x}" data-y="{y}"'
            cues = escape(json.dumps(chapter['cues'],ensure_ascii=False),quote=True)
            parts.append(f'<section data-time="{chapter["at"]}" data-frame="{base}-{i}.webp" {point} data-cues="{cues}">{section}</section>')
        return f"""
<div class="lesson{wide} {device}" data-duration="{duration}" style="--ratio:{width/height}">
<button type="button" class="mode" hidden data-search-exclude="true">{word('Text only','Только текст')}</button>
<div class="watch">
<div class="stage"><div class="picture"><span class="rim" aria-hidden="true"></span>
<video controls playsinline muted preload="none" poster="{base}-0.webp" width="{width}" height="{height}" aria-label="{title}"><source src="{base}.mp4" type="video/mp4"></video>
<img class="still" alt="" hidden><span class="point" hidden></span>
</div></div>
<div class="screen-caption" aria-hidden="true"></div>
<div class="transport" hidden>
{button('toggle',word('Play','Смотреть'),icon('play')+icon('pause')+icon('replay'))}
{button('back',word('Back 5 seconds','Назад на 5 секунд'),icon('replay')+'<span data-search-exclude="true">5</span>')}
<div class="seek"><input type="range" aria-label="{word('Seek','Перемотка')}" value="0" min="0" max="{duration}" step="0.1"></div>
<span class="time"></span>
{button('expand',word('Full screen','На весь экран'),icon('full'))}
</div></div>
<div class="read">
<nav class="chapters" aria-label="{word('Steps','Шаги')}" hidden></nav>
<div class="pick" hidden>{button('previous',word('Previous step','Предыдущий шаг'),icon('left'))}<select aria-label="{word('Choose step','Выбрать шаг')}"></select>{icon('down')}{button('next',word('Next step','Следующий шаг'),icon('right'))}</div>
<div class="instructions">{''.join(parts)}</div>
<div class="notice" role="status"></div>
</div></div>"""
    def picture(match):
        name, alt = match.groups()
        if not (MEDIA / f'{name}.{language}.webp').exists():
            return ''
        return f'<img class="window" src="../media/{name}.webp" alt="{escape(alt)}">'

    html = re.sub(r'<!-- picture ([a-z.-]+) (.+?) -->', picture, html)
    return GROUP.sub(render, html)
