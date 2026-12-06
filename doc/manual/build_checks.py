"""Build checks for the manual.

`properdocs build` fails on any warning, as `--strict` would, so broken links
or anchors never reach a deployment. This also covers `mike deploy`, which runs
`properdocs build` without `--strict`. `properdocs serve` only shows warnings so
the live preview keeps running while a page is being fixed.

ProperDocs decides whether to count warnings before plugin events run, so
enabling `config.strict` from a hook would be too late. This hook counts them
itself instead.

The hook also checks that every `data-rf-standalone` link uses a kind defined in
`extra.standalone_links`.
"""

import logging
import re

from properdocs.exceptions import Abort
from properdocs.utils import CountHandler

log = logging.getLogger("properdocs.build_checks")
_warnings: CountHandler | None = None
_standalone = re.compile(r'data-rf-standalone="([^"]*)"')


def on_startup(command, dirty):
    global _warnings
    # `serve --clean` reports itself as "build" and is strict as well.
    if command == "serve":
        _warnings = None
        return
    _warnings = CountHandler()
    _warnings.setLevel(logging.WARNING)
    logging.getLogger("properdocs").addHandler(_warnings)


def on_post_build(config):
    if _warnings and (counts := _warnings.get_counts()):
        found = ", ".join(
            f"{count} {level.lower()}" + ("s" if count != 1 else "")
            for level, count in counts
        )
        raise Abort(
            f"Aborted with {found}. Fix them before deploying; "
            "'properdocs serve' shows them without stopping the preview."
        )


def on_page_content(html, page, config, files):
    """Warn about `data-rf-standalone` kinds missing from `extra.standalone_links`."""
    known = config.extra.get("standalone_links", {})
    for kind in sorted(set(_standalone.findall(html)) - set(known)):
        log.warning(
            "%s: unknown data-rf-standalone kind '%s'. Use one of %s or add it "
            "to extra.standalone_links in properdocs.yml.",
            page.file.src_uri,
            kind,
            ", ".join(known),
        )
    return html
