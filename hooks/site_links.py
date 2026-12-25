"""Keep navigation relative to the open copy of the documentation."""

from html.parser import HTMLParser
import re
from urllib.parse import urlsplit

from mkdocs.exceptions import PluginError
from mkdocs.structure.nav import Link


def on_nav(nav, config, files):
    # Providers have no Russian source file in the i18n navigation tree.
    if config.theme["language"] == "ru":
        nav.items.append(Link("Провайдерам (на английском)", "providers/"))


def relative_alternates(config, home=False):
    # i18n supplies an attribute on pages and a mapping on static templates.
    for alternate in getattr(config.extra, "alternate", config.extra["alternate"]):
        if home or alternate["link"].startswith("/"):
            alternate["link"] = "ru/" if alternate["lang"] == "ru" else "./"


def on_page_context(context, page, config, nav):
    relative_alternates(config)


def on_template_context(context, template_name, config):
    if template_name == "404.html":
        context["error_root"] = context["base_url"]
        context["base_url"] = "."
        relative_alternates(config, home=True)


class PageLinks(HTMLParser):
    def handle_starttag(self, tag, attrs):
        if tag not in ("a", "area"):
            return
        href = dict(attrs).get("href") or ""
        url = urlsplit(href)
        if (not url.netloc and url.path.startswith("/")) or url.hostname == self.host:
            raise PluginError(f"{self.source}: use a relative documentation link instead of {href!r}")


def check_links(output, source, config):
    parser = PageLinks()
    parser.host = urlsplit(config.site_url).hostname
    parser.source = source
    parser.feed(output)
    parser.close()


def on_post_page(output, page, config):
    check_links(output, page.file.src_uri, config)


def on_post_template(output, template_name, config):
    if template_name.endswith(".html"):
        check_links(output, template_name, config)


def on_page_markdown(markdown, page, config, files):
    # Only the website button and bot messages are copied into other sites.
    source = page.file.src_uri
    host = re.escape(urlsplit(config.site_url).hostname)
    fence = None
    section = None
    for number, line in enumerate(page.file.content_string.splitlines(), 1):
        text = line.strip()
        if text.startswith("## "):
            section = text
        if text.startswith("```"):
            fence = text[3:] or None
        if not re.search(rf"//{host}(?=[:/?#]|$)", line, re.I):
            continue
        if source == "providers/your-users.md" and (section, fence) in {
            ("## Website", "html"), ("## Text for a bot", "text")
        }:
            continue
        raise PluginError(f"{source}:{number}: use a relative documentation link")
