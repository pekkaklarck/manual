"""Keep the site navigation on the print page.

mkdocs-print-site-plugin 3.0 appends a style to the print page that hides
Material's tabs, search and navigation sidebar, because the print page has its
own contents. The manual's print page should look like any other page, only
with the whole manual on it, so this hook takes that style out again. Printing
is not affected: Material does not print the header and sidebars.

The plugin builds the page's table of contents in the right sidebar from the
navigation only: chapters and pages, without the headings inside the pages.
This hook adds the headings down to `_DEEPEST_HEADING`, numbered as on the
print page, so the sidebar leads into a page as it does on the page itself.
The contents at the start of the print page stay as they are.
"""

from pathlib import Path

from mkdocs.structure.toc import AnchorLink
from mkdocs_print_site_plugin.plugin import HIDE_NAVIGATION_STYLE
from mkdocs_print_site_plugin.renderer import Renderer
from mkdocs_print_site_plugin.urls import get_page_key

# The deepest heading of a page shown in the sidebar (a page's h2 is level 2).
_DEEPEST_HEADING = 3

# The plugin's method that the hook wraps.
_original_write_combined = Renderer.write_combined


def _write_combined_with_headings(self, nav_items, *args, **kwargs):
    # The plugin renders its own contents before it returns, so adding to the
    # sidebar's entries here leaves the printed contents unchanged.
    html, toc = _original_write_combined(self, nav_items, *args, **kwargs)
    _add_headings(list(toc), _pages_by_key(nav_items))
    return html, toc


Renderer.write_combined = _write_combined_with_headings


def _pages_by_key(items, pages=None):
    pages = {} if pages is None else pages
    for item in items:
        if item.is_page:
            pages[get_page_key(item.url)] = item
        if item.is_section:
            _pages_by_key(item.children, pages)
    return pages


def _add_headings(links, pages, prefix=""):
    """Give each page's entry its headings, before the pages that follow it."""
    for i, link in enumerate(links, start=1):
        number = f"{prefix}{i}"
        _add_headings(link.children, pages, f"{number}.")
        page = pages.get(link.id)
        if page is not None:
            link.children = _headings(_page_headings(page), link.id, number, link.level + 1) + link.children


def _page_headings(page):
    """The headings below the page's title."""
    top = list(page.toc)
    if len(top) == 1 and top[0].level == 1:
        return top[0].children
    return top


def _headings(headings, page_key, prefix, level):
    links = []
    for i, heading in enumerate(headings, start=1):
        if heading.level > _DEEPEST_HEADING:
            continue
        number = f"{prefix}.{i}"
        # The plugin prefixes the ids of a page's elements with its page key.
        link = AnchorLink(f"{number} {heading.title}", f"{page_key}-{heading.id}", level)
        link.children = _headings(heading.children, page_key, number, level + 1)
        links.append(link)
    return links


# The plugin writes the print page in its `on_post_build` (priority 60).
def on_post_build(config):
    plugin = config.plugins.get("print-site")
    if plugin is None or not plugin.config.get("enabled"):
        return
    path = Path(plugin.print_page.file.abs_dest_path)
    html = path.read_text(encoding="utf-8")
    if HIDE_NAVIGATION_STYLE not in html:
        raise ValueError(f"The print page plugin's navigation style is not in {path}")
    path.write_text(html.replace(HIDE_NAVIGATION_STYLE, ""), encoding="utf-8")
