"""Provide the documented Robot Framework version as `extra.robot_version`.

The print page cover shows it. The version is read from `src/robot/version.py`
as text, because importing `robot` here would import the copy only for this.
"""

import re
from pathlib import Path

_VERSION_FILE = Path(__file__).parents[3] / "src/robot/version.py"


def on_config(config):
    match = re.search(r'^VERSION = "([^"]+)"', _VERSION_FILE.read_text(), re.M)
    if not match:
        raise ValueError(f"No VERSION in {_VERSION_FILE}")
    config.extra["robot_version"] = match.group(1)
    return config
