"""Generate standard library documentation.

Each library gets its Libdoc page (`libraries/BuiltIn.html`), its spec file
(`libraries/BuiltIn.json`) and a page of the Manual (`libraries/BuiltIn.md`,
at `libraries/BuiltIn/`) that shows the Libdoc page below the Manual's header
(`overrides/library.html`). The pages are in the `nav` of properdocs.yml.

A library whose documentation cannot be generated is reported as a warning and
left out. The build checks hook turns that warning into a failed build, so a
deployment never lacks a library or publishes the wrong one.
"""

import logging
import sys
import tempfile
from pathlib import Path

import mkdocs_gen_files

root = Path(__file__).parents[4]

# Make sure `robot` is imported from right place and contains latest changes.
sys.path.insert(0, str(root / "src"))
for name in sorted(sys.modules):
    if name == "robot" or name.startswith("robot."):
        sys.modules.pop(name)


from robot.libdoc import libdoc

log = logging.getLogger("properdocs.libraries")


def generate(name):
    # Separate outputs per library: a failed run must not leave another
    # library's documentation behind to be published under this name.
    with tempfile.TemporaryDirectory(prefix="manual-libdoc-") as directory:
        html_temp = Path(directory, f"{name}.html")
        json_temp = Path(directory, f"{name}.json")
        if libdoc(name, str(html_temp), quiet=True) or libdoc(
            name, str(json_temp), specdocformat="RAW", quiet=True
        ):
            log.warning(
                "Generating documentation for the %s library failed; "
                "see the Libdoc error above.",
                name,
            )
            return
        for temp in html_temp, json_temp:
            with mkdocs_gen_files.open(f"libraries/{temp.name}", "w") as file:
                file.write(temp.read_text(encoding="UTF-8"))
    with mkdocs_gen_files.open(f"libraries/{name}.md", "w") as file:
        file.write(PAGE.format(name=name))


PAGE = """\
---
title: {name}
description: "Keyword documentation of the {name} standard library of Robot Framework."
template: library.html
hide:
  - toc
  - footer
---

[{name} library documentation]({name}.html)
"""


for name in [
    "BuiltIn",
    "Collections",
    "DateTime",
    "Dialogs",
    "OperatingSystem",
    "Process",
    "Screenshot",
    "String",
    "Telnet",
    "XML",
]:
    generate(name)
