"""Clean up the HTML of a page before `llmstxt` converts it to Markdown.

`llmstxt` loads this module by path (its `preprocess` option) and calls
`preprocess()` for every page listed in `llms.txt`, after its own cleanup.
"""

import re

# A relative link to a directory URL with an optional fragment.
_DIR_LINK = re.compile(r"^(?![a-z][a-z0-9+.-]*:|/|#)(?P<path>(?:[^#?]*/)?)(?P<fragment>#.*)?$")


def preprocess(soup, output):
    for link in soup.find_all("a", href=True):
        _fix_link(link)
    # Material admonitions and collapsible blocks become quotes with a bold title,
    # otherwise the title is a loose paragraph ("Note") before the content.
    for block in soup.select("div.admonition, details"):
        _admonition_to_quote(soup, block)
    # markdownify indents the second paragraph of a definition by four spaces,
    # which then becomes a code block. A list item with a bold term keeps the
    # paragraphs together.
    for dl in soup.find_all("dl"):
        _definition_list_to_list(soup, dl)


def _fix_link(link):
    # `llmstxt` itself turns `syntax/data/` into `syntax/data/index.md`, but
    # leaves `syntax/data/#escaping` pointing to the HTML page. Links rewritten
    # here no longer end with `/`, so its own rewrite does not apply to them.
    match = _DIR_LINK.match(link["href"])
    if not match or not match["path"] and not match["fragment"]:
        return
    path, fragment = match["path"], match["fragment"] or ""
    # The API reference has no Markdown version; link to its HTML pages.
    page = "index.html" if re.search(r"(^|/)api/", path) else "index.md"
    link["href"] = f"{path}{page}{fragment}"


def _admonition_to_quote(soup, block):
    # Only the block's own title, not one of a nested admonition.
    title = block.find(class_="admonition-title", recursive=False) or block.find("summary", recursive=False)
    if title:
        strong = soup.new_tag("strong")
        strong.extend(list(title.contents))    # Keeps code and links in the title.
        title.name = "p"
        title.attrs = {}
        title.append(strong)
    block.name = "blockquote"
    block.attrs = {}


def _definition_list_to_list(soup, dl):
    items = []
    for child in dl.find_all(["dt", "dd"], recursive=False):
        if child.name == "dt" or not items:
            items.append(soup.new_tag("li"))
        if child.name == "dt":
            term = soup.new_tag("strong")
            term.extend(list(child.contents))
            paragraph = soup.new_tag("p")
            paragraph.append(term)
            items[-1].append(paragraph)
        else:
            items[-1].extend(list(child.contents))
    dl.clear()
    dl.name = "ul"
    dl.attrs = {}
    dl.extend(items)
