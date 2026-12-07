"""Print section index pages, each with a chapter contents, on the print page.

With `mkdocs-section-index`, a section's `index.md` is not a child page but
the section itself: one object that is both a section and a page. The print
page plugin (mkdocs-print-site-plugin 3.0) checks for a section first and
prints only the section's title, so the index page's text is lost, and a
section without other pages, like Install, is left out altogether.

This hook makes the plugin print such a section as a page whose children
follow it, a case the plugin already supports for blog posts. Remove that part
once the plugin handles section pages itself, see
https://github.com/timvink/mkdocs-print-site-plugin/issues/177.

The printed section page then ends with the chapter's contents: its pages and
their sections, or the sections of the page itself if it has no pages. The
links are written as in any page, so the plugin turns them into links within
the print page like all others.

Every page on the print page starts with a link back up: the pages of a
chapter to the chapter's contents, the other pages to the print page's
contents. With some 450 pages, a reader following a link needs a way back.
"""

import re
from html import escape

from properdocs.utils import get_relative_url
from mkdocs_print_site_plugin.renderer import Renderer
from mkdocs_print_site_plugin.urls import get_page_key

# The plugin's methods that the hook wraps.
_original_printable = Renderer._printable
_original_render_items = Renderer._render_items

# The id of the plugin's table of contents, and the id given here to a
# chapter's contents, which the plugin prefixes with the chapter's page key.
_CONTENTS = "print-page-toc"
_CHAPTER_CONTENTS = "rf-chapter-contents"
_PAGE_START = re.compile(r'<section class="print-page" id="([^"]+)"[^>]*>')


class _SectionAsPage:
    """A section page that the print page plugin treats as a page."""

    is_section = False
    number = None

    def __init__(self, section):
        self._section = section

    def __getattr__(self, name):
        return getattr(self._section, name)

    @property
    def html(self):
        return self._section.html + _chapter_contents(self._section, self.number)


def _chapter_contents(section, number):
    pages = [child for child in section.children if child.is_page]
    if pages:
        items = "".join(
            _item(f"{number}.{i}", page.title, get_relative_url(page.url, section.url), _second_level_headings(page))
            for i, page in enumerate(pages, start=1)
        )
    else:
        items = "".join(
            _item(f"{number}.{i}", heading.title, f"#{heading.id}")
            for i, heading in enumerate(_second_level_headings(section), start=1)
        )
    if not items:
        return ""
    return f'<nav class="rf-chapter-toc" id="{_CHAPTER_CONTENTS}" aria-label="Chapter contents"><ul>{items}</ul></nav>'


def _second_level_headings(page):
    """The second level headings of a page, which the print page numbers."""
    top = list(page.toc)
    if len(top) == 1 and top[0].level == 1:
        top = top[0].children
    return [heading for heading in top if heading.level == 2]


def _item(number, title, url, headings=()):
    children = "".join(
        _item(f"{number}.{i}", heading.title, f"{url}#{heading.id}") for i, heading in enumerate(headings, start=1)
    )
    children = f"<ul>{children}</ul>" if children else ""
    # Titles from the navigation and table of contents are HTML already.
    return f'<li><a href="{escape(url)}">{number} {title}</a>{children}</li>'


def _printable_with_section_pages(self, items):
    items = [_SectionAsPage(item) if item.is_section and item.is_page else item for item in items]
    for item in items:
        if isinstance(item, _SectionAsPage):
            self.page_children[id(item)] = item.children
    return _original_printable(self, items)


def _render_items_with_section_pages(self, items, heading_styles, level=0, prefix=""):
    # The plugin numbers items by their position as it renders them.
    for i, (item, _) in enumerate(items, start=1):
        if isinstance(item, _SectionAsPage):
            item.number = f"{prefix}{i}"
    items_html, anchor_links = _original_render_items(self, items, heading_styles, level, prefix)
    # Added after the plugin rewrote the page's links, which it would prefix.
    if level == 0:
        items_html = _add_contents_links(items_html, _contents_targets(items))
    return items_html, anchor_links


def _contents_targets(items, target=_CONTENTS, targets=None):
    """Map the page key of each printed page to the contents it links back to."""
    targets = {} if targets is None else targets
    for item, children in items:
        if item.is_page:
            key = get_page_key(item.url)
            targets[key] = target
            if isinstance(item, _SectionAsPage):
                _contents_targets(children, f"{key}-{_CHAPTER_CONTENTS}", targets)
            else:
                _contents_targets(children, target, targets)
    return targets


def _add_contents_links(items_html, targets):
    def add_link(match):
        target = targets.get(match.group(1))
        if not target:
            return match.group()
        label = "Contents" if target == _CONTENTS else "Chapter contents"
        return f'{match.group()}<a class="rf-contents-link" href="#{target}">&uarr; {label}</a>'

    return _PAGE_START.sub(add_link, items_html)


def on_config(config):
    Renderer._printable = _printable_with_section_pages
    Renderer._render_items = _render_items_with_section_pages
