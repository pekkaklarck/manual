#!/usr/bin/env python

"""Generate syntax highlighting CSS files for light and dark modes.

Usage: {name} <mode> <style>

Parameters:
  mode:   Either 'dark' or 'light'.
  style:  Any style name recognized by Pygments. See https://pygments.org/styles
          for alternatives. Using high contrast styles on top is recommended!
"""

import sys
from pathlib import Path

from pygments.formatters import HtmlFormatter

try:
    mode, style_name = sys.argv[1:]
    if mode not in ["dark", "light"]:
        raise ValueError
except ValueError:
    sys.exit(__doc__.format(name=sys.argv[0]))

path = Path(__file__).parent / f"highlight-{mode}.css"
styles = HtmlFormatter(style=style_name).get_style_defs(".highlight")
rules = "".join(f"  {line}\n" for line in styles.splitlines() if line.startswith(".highlight"))

# Printing is always light: the dark colors apply on the screen only, and the
# light colors also apply to the dark scheme when printing. Each scope is a
# media query, or None for all media, and a color scheme selector.
SCOPES = {
    "light": [(None, "default"), ("print", "slate")],
    "dark": [("screen", "slate")],
}

with open(path, "w") as file:
    file.write(f"""\
/* Syntax highlighting for the {mode} mode using Pygments style '{style_name}'.

   Generated using 'generate_highlight_css' script. DO NOT EDIT MANUALLY!
*/
""")
    for media, scheme in SCOPES[mode]:
        block = f'[data-md-color-scheme="{scheme}"] {{\n{rules}}}\n'
        file.write(f"@media {media} {{\n{block}}}\n" if media else block)

print(path)
