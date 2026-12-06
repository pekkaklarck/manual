import importlib.util
import logging
import unittest
from pathlib import Path
from types import SimpleNamespace

from properdocs.exceptions import Abort

HOOK = Path(__file__).resolve().parents[1] / "build_checks.py"


def load_hook():
    spec = importlib.util.spec_from_file_location("build_checks", HOOK)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class StrictBuildTest(unittest.TestCase):
    def setUp(self):
        self.hook = load_hook()
        self.logger = logging.getLogger("properdocs")

    def tearDown(self):
        if self.hook._warnings:
            self.logger.removeHandler(self.hook._warnings)

    def warn(self):
        # Not inside assertLogs: it swaps out the logger's handlers, the hook's included.
        self.logger.warning("Broken link")

    def test_build_aborts_on_warnings(self):
        self.hook.on_startup(command="build", dirty=False)
        self.warn()
        with self.assertRaisesRegex(Abort, "1 warning\\."):
            self.hook.on_post_build(config=None)

    def test_build_without_warnings_passes(self):
        self.hook.on_startup(command="build", dirty=False)
        self.hook.on_post_build(config=None)

    def test_serve_only_warns(self):
        self.hook.on_startup(command="serve", dirty=False)
        self.warn()
        self.hook.on_post_build(config=None)


class StandaloneKindTest(unittest.TestCase):
    config = SimpleNamespace(extra={"standalone_links": {"json-spec": "Opens JSON"}})
    page = SimpleNamespace(file=SimpleNamespace(src_uri="libraries/index.md"))

    def render(self, html):
        return load_hook().on_page_content(
            html, page=self.page, config=self.config, files=None
        )

    def test_known_kind_is_accepted(self):
        with self.assertNoLogs("properdocs", logging.WARNING):
            self.render('<a data-rf-standalone="json-spec" href="A.json">A</a>')

    def test_unknown_kind_warns(self):
        with self.assertLogs("properdocs", logging.WARNING) as logs:
            html = self.render('<a data-rf-standalone="json-specs" href="A.json">A</a>')
        self.assertIn(
            "libraries/index.md: unknown data-rf-standalone kind 'json-specs'",
            logs.output[0],
        )
        self.assertIn("A.json", html)


if __name__ == "__main__":
    unittest.main()
