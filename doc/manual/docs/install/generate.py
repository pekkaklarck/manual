"""Generate installation instructions.

They are copied from `INSTALL.md` at the project root.
"""

from pathlib import Path

import mkdocs_gen_files

root = Path(__file__).parents[4]
source = root / "INSTALL.md"
target = Path("install/index.md")

# The description of the page for link previews (`social` plugin).
FRONT_MATTER = """\
---
description: "How to install Robot Framework: installing Python, installing with pip or \
from source, verifying the installation, and virtual environments."
---

"""

with mkdocs_gen_files.open(target, "w") as file:
    file.write(FRONT_MATTER + source.read_text(encoding="UTF-8"))

mkdocs_gen_files.set_edit_path(target, "../../.." / source.relative_to(root))
