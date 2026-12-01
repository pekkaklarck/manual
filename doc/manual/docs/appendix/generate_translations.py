#  Copyright 2016-     Robot Framework Foundation
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.

"""Generate Manual's translation sections from current Robot Framework source."""

import re
import sys
from pathlib import Path

import mkdocs_gen_files
from markdown.extensions.toc import slugify

ROOT = Path(__file__).resolve().parents[4]

# Make sure `robot` is imported from right place and contains latest changes.
sys.path.insert(0, str(ROOT / "src"))
for name in sorted(sys.modules):
    if name == "robot" or name.startswith("robot."):
        sys.modules.pop(name)


from robot.api import Language


class LanguageWrapper:

    def __init__(self, lang):
        self.lang = lang

    def __getattr__(self, name):
        value = getattr(self.lang, name)
        if value is None:
            return ""
        if isinstance(value, list):
            value = ", ".join(value)
        return value

    @property
    def new_in(self):
        new_in = re.search(r"New in Robot Framework [\d.]+\.", self.lang.__doc__)
        return ("\n" + new_in[0] + "\n") if new_in else ""


TEMPLATE = """\
## {lang.name} ({lang.code})

{lang.new_in}

### Section headers

|     Header     |          Translation          |
|----------------|-------------------------------|
| Settings       | {lang.settings_header}        |
| Variables      | {lang.variables_header}       |
| Test Cases     | {lang.test_cases_header}      |
| Tasks          | {lang.tasks_header}           |
| Keywords       | {lang.keywords_header}        |
| Comments       | {lang.comments_header}        |

### Imports

|     Import     |          Translation          |
|----------------|-------------------------------|
| Library        | {lang.library_setting}        |
| Resource       | {lang.resource_setting}       |
| Variables      | {lang.variables_setting}      |

### Settings

|    Setting     |          Translation          |
|----------------|-------------------------------|
| Name           | {lang.name_setting}           |
| Documentation  | {lang.documentation_setting}  |
| Metadata       | {lang.metadata_setting}       |
| Suite Setup    | {lang.suite_setup_setting}    |
| Suite Teardown | {lang.suite_teardown_setting} |
| Test Setup     | {lang.test_setup_setting}     |
| Task Setup     | {lang.task_setup_setting}     |
| Test Teardown  | {lang.test_teardown_setting}  |
| Task Teardown  | {lang.task_teardown_setting}  |
| Test Template  | {lang.test_template_setting}  |
| Task Template  | {lang.task_template_setting}  |
| Test Timeout   | {lang.test_timeout_setting}   |
| Task Timeout   | {lang.task_timeout_setting}   |
| Test Tags      | {lang.test_tags_setting}      |
| Task Tags      | {lang.task_tags_setting}      |
| Keyword Tags   | {lang.keyword_tags_setting}   |
| Tags           | {lang.tags_setting}           |
| Setup          | {lang.setup_setting}          |
| Teardown       | {lang.teardown_setting}       |
| Template       | {lang.template_setting}       |
| Timeout        | {lang.timeout_setting}        |
| Arguments      | {lang.arguments_setting}      |

### BDD prefixes

|     Prefix     |          Translation          |
|----------------|-------------------------------|
| Given          | {lang.given_prefixes}         |
| When           | {lang.when_prefixes}          |
| Then           | {lang.then_prefixes}          |
| And            | {lang.and_prefixes}           |
| But            | {lang.but_prefixes}           |

### Boolean strings

|   True/False   |          Translation          |
|----------------|-------------------------------|
| True           | {lang.true_strings}           |
| False          | {lang.false_strings}          |
"""

DEPRECATIONS = """\

### Deprecations

| Old term | New term | Deprecated in |
|----------|----------|---------------|
"""


def generate_translations(languages: list[type[Language]]) -> str:
    result = []
    for lang in languages:
        doc = TEMPLATE.format(lang=LanguageWrapper(lang))
        # Deprecation metadata was added in Robot Framework 7.5.
        if deprecations := getattr(lang, "deprecations", None):
            doc += DEPRECATIONS
            for old, (new, version) in deprecations.items():
                doc += f"| {old} | {new} | Robot Framework {version} |\n"
            doc += "\n"
        result.append(doc)
    return "\n".join(result)


def list_translations(languages: list[type[Language]]) -> str:
    result = []
    for lang in languages:
        title = f"{lang.name} ({lang.code})"
        anchor = slugify(title, "-")
        result.append(f"- [{title}](../appendix/translations.md#{anchor})")
    return "\n".join(result)


def update(path: str, updates: str):
    source = (ROOT / "doc/manual/docs" / path).read_text(encoding="UTF-8")
    with mkdocs_gen_files.open(path, "w") as file:
        file.write(source.replace("<!-- GENERATED TRANSLATIONS -->", updates))
    mkdocs_gen_files.set_edit_path(path, path)


languages = sorted(
    (lang for lang in Language.__subclasses__() if lang.code != "en"),
    key=lambda lang: lang.code,
)
update("appendix/translations.md", generate_translations(languages))
update("syntax/data.md", list_translations(languages))
