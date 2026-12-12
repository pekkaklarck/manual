import importlib.util
import unittest
from pathlib import Path

import griffe

EXTENSION = Path(__file__).resolve().parents[1] / "api" / "libdoc_links.py"


def load_extension():
    spec = importlib.util.spec_from_file_location("libdoc_links", EXTENSION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


links = load_extension()

LIBRARY = '''
from pathlib import Path

from robot.api.deco import keyword


class _Mixin:

    def should_be_equal(self):
        """See [VAR syntax], [the docs][VAR syntax] and [Example].

        Also `[VAR syntax]` and [Own] and [Run Keyword].

        ```robotframework
        Log    [VAR syntax]
        ```

        [own]: https://own.example "Own"
        """


class Lib(_Mixin):
    """Library.

    # Example

    ## `datetime` object

    [VAR syntax]: https://var.example
    [Own]: https://library.example
    """

    @keyword("Run Keyword")
    def run(self):
        """Not [Should be equal], [should_be_equal] or [importing], but [Unknown]."""

    def _private(self):
        """[Should Be Equal]"""


class Helper:

    def write(self, path: "str | Path"):
        """Use [Write] or [datetime object] with a [path]."""
'''


def rewritten(path):
    with griffe.temporary_visited_module(LIBRARY, module_name="Lib") as module:
        library = links.Library(module)
        for obj in links.objects(module):
            if obj.docstring:
                value = obj.docstring.value
                obj.docstring.value = links.rewrite(value, library.resolver(value))
        return module[path].docstring.value


class ReferenceLinkTest(unittest.TestCase):

    def test_library_definitions_become_inline_links(self):
        doc = rewritten("_Mixin.should_be_equal")
        self.assertIn("See [VAR syntax](<https://var.example>), ", doc)
        self.assertIn("[the docs](<https://var.example>)", doc)

    def test_own_definition_wins(self):
        doc = rewritten("_Mixin.should_be_equal")
        self.assertIn('[Own](<https://own.example> "Own")', doc)

    def test_code_is_left_alone(self):
        doc = rewritten("_Mixin.should_be_equal")
        self.assertIn("Also `[VAR syntax]` and", doc)
        self.assertIn("Log    [VAR syntax]\n", doc)

    def test_definitions_are_kept(self):
        doc = rewritten("Lib")
        self.assertIn("[VAR syntax]: https://var.example", doc)


class KeywordAndSectionLinkTest(unittest.TestCase):

    def test_keywords_ignore_case_spaces_and_underscores(self):
        doc = rewritten("Lib.run")
        self.assertIn("[Should be equal][Lib.Lib.should_be_equal]", doc)
        self.assertIn("[should_be_equal][Lib.Lib.should_be_equal]", doc)

    def test_keyword_decorator_name(self):
        doc = rewritten("_Mixin.should_be_equal")
        self.assertIn("[Run Keyword][Lib.Lib.run]", doc)

    def test_sections(self):
        self.assertIn("[Example][Lib.Lib--example]", rewritten("_Mixin.should_be_equal"))
        self.assertIn("[importing][Lib.Lib]", rewritten("Lib.run"))
        self.assertIn("[datetime object][Lib.Lib--datetime-object]",
                      rewritten("Helper.write"))

    def test_keywords_of_other_classes(self):
        self.assertIn("[Write][Lib.Helper.write]", rewritten("Helper.write"))

    def test_types(self):
        self.assertIn("a [path][pathlib.Path].", rewritten("Helper.write"))

    def test_unknown_is_left_alone(self):
        self.assertIn("but [Unknown].", rewritten("Lib.run"))


if __name__ == "__main__":
    unittest.main()
