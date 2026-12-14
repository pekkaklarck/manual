import importlib.util
import unittest
from pathlib import Path
from types import SimpleNamespace

HOOK = Path(__file__).resolve().parents[1] / "print" / "section_pages.py"


def load_hook():
    spec = importlib.util.spec_from_file_location("section_pages", HOOK)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


section_pages = load_hook()


def heading(title, id, level=2, children=()):
    return SimpleNamespace(title=title, id=id, level=level, children=list(children))


def page(title, url, toc=()):
    return SimpleNamespace(title=title, url=url, is_page=True, is_section=False, toc=list(toc))


class ChapterContentsTest(unittest.TestCase):
    def setUp(self):
        self.builtin = page("BuiltIn", "libraries/BuiltIn/")
        self.xml = page("XML", "libraries/XML/")
        self.section = SimpleNamespace(
            url="libraries/", children=[self.builtin, self.xml],
            toc=[heading("Libraries", "libraries", 1, [
                heading("Standard libraries", "standard-libraries"),
                heading("External libraries", "external-libraries"),
            ])],
        )

    def test_printed_pages(self):
        html = section_pages._chapter_contents(self.section, "4", {id(self.builtin)})
        self.assertIn('href="BuiltIn/">4.1 BuiltIn', html)
        self.assertNotIn("XML", html)

    def test_headings_when_no_page_is_printed(self):
        html = section_pages._chapter_contents(self.section, "4", set())
        self.assertIn('href="#standard-libraries">4.1 Standard libraries', html)
        self.assertIn('href="#external-libraries">4.2 External libraries', html)
        self.assertNotIn("BuiltIn", html)

    def test_all_pages_without_printed_pages(self):
        html = section_pages._chapter_contents(self.section, "4")
        self.assertIn("4.1 BuiltIn", html)
        self.assertIn("4.2 XML", html)


if __name__ == "__main__":
    unittest.main()
