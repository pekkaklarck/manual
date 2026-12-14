"""Configure the `llmstxt` plugin from the navigation and the mike version.

The `llms.txt` sections follow the top-level `nav:` entries, so a new page needs
no extra configuration. The selection is that of the print page: Markdown pages
in `nav:` (the API reference is navigated by literate-nav and the Libdoc HTML of
the standard libraries is not a page) minus the `print-site` plugin's `exclude`
patterns, so an exclusion added there applies here as well.

Links in the generated files are absolute. Under mike the pages of a version
live below `<site_url><version>/`, so the base URL gets the deployed version.
The canonical URLs of the HTML pages point to `latest/` instead (mike's
`canonical_version`), which is right for search engines; an `llms.txt` should
describe the version it was built with.

Page-level cleanup of the HTML is in `preprocess.py`, the code fence fix in
`code_fences.py`.
"""

import os
from fnmatch import fnmatchcase
from urllib.parse import urljoin

from mkdocs.plugins import event_priority


def _pages(entry):
    if isinstance(entry, str):
        return [entry] if entry.endswith(".md") else []
    if isinstance(entry, dict):
        entry = entry.values()
    return [page for item in entry for page in _pages(item)]


@event_priority(100)    # Before `llmstxt` reads its config and `mike` changes `site_url`.
def on_config(config):
    excluded = config.plugins["print-site"].config["exclude"]
    sections = {}
    for entry in config.nav:
        for title, value in entry.items():
            pages = [page for page in _pages(value)
                     if not any(fnmatchcase(page, pattern) for pattern in excluded)]
            if pages:
                sections[title] = pages
    plugin = config.plugins["llmstxt"]
    plugin.config.sections = sections
    # The plugin opens `preprocess` relative to the working directory; make it
    # relative to properdocs.yml like the other paths there.
    if plugin.config.preprocess and not os.path.isabs(plugin.config.preprocess):
        config_dir = os.path.dirname(config.config_file_path)
        plugin.config.preprocess = os.path.join(config_dir, plugin.config.preprocess)
    version = os.environ.get("MIKE_DOCS_VERSION")
    plugin.config.base_url = urljoin(config.site_url, f"{version}/") if version else config.site_url
    # For the `<link rel="alternate" type="text/markdown">` in `overrides/main.html`.
    config.extra["llms_pages"] = [page for pages in sections.values() for page in pages]
    return config
