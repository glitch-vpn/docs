"Render an illustrated walk for each device in the guide."
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).parent))
from illustrated import illustrate  # noqa: E402

GROUP = re.compile(r'<!-- film ([a-z0-9-]+) -->(.*?)<!-- /film -->', re.S)


def on_page_content(html, page, config, files):
    # Separate adjacent device names in Material's plain-text search snippets.
    html = html.replace('</label><label for="__tabbed_', '</label> <label for="__tabbed_')
    ru = page.file.src_uri.endswith('.ru.md') or page.url.startswith('ru/') or config.theme['language'] == 'ru'
    language = 'ru' if ru else 'en'
    slug = Path(page.file.src_uri).name.split('.')[0]
    page.meta['illustrated'] = bool(GROUP.search(html))
    return illustrate(html, GROUP, slug, language) if page.meta['illustrated'] else html
