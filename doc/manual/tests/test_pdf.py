"""Regression checks for navigation and content in the offline manual."""

import importlib.util
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

from bs4 import BeautifulSoup, Tag

spec = importlib.util.spec_from_file_location(
    "manual_pdf", Path(__file__).parents[1] / "pdf.py"
)
assert spec is not None and spec.loader is not None
pdf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pdf)


class PdfDocumentTest(unittest.TestCase):
    def element(self, root: Tag, selector: str) -> Tag:
        node = root.select_one(selector)
        if node is None:
            self.fail(f"Missing expected element: {selector}")
        return node

    def document(self, *sources) -> BeautifulSoup:
        articles = [
            {
                "url": url,
                "source": f"{url}index.md",
                "article": BeautifulSoup(source, "html.parser").article,
            }
            for url, source in sources
        ]
        return BeautifulSoup(
            pdf._document(
                articles,
                "http://127.0.0.1:1234/",
                "https://example.org/manual/dev/",
                "Development edition",
            ),
            "html.parser",
        )

    def test_contents_distinguish_sections_from_chapters_using_site_navigation(self):
        section = SimpleNamespace(
            title="Extend", children=[], is_section=True, is_page=False
        )

        def page(url, title, is_index):
            return SimpleNamespace(
                url=url,
                title=title,
                ancestors=[section],
                file=SimpleNamespace(src_uri=url + "index.md"),
                content=f"<h1>{title}</h1><h2>Details</h2>",
                is_page=True,
                is_index=is_index,
            )

        overview = page("extend/", "Extend", True)
        chapter = page("extend/libraries/", "Creating test libraries", False)
        nested_index = page("extend/libdoc/", "Libdoc", True)
        section.children = [overview, chapter, nested_index]
        articles = pdf._articles(Path(), section.children)
        self.assertTrue(articles[0]["section_index"])
        self.assertFalse(articles[2]["section_index"])
        document = BeautifulSoup(
            pdf._document(articles, "http://localhost/", "https://example.org/", "dev"),
            "html.parser",
        )
        groups = document.select(".pdf-contents > ol > .pdf-toc-section")
        self.assertEqual(len(groups), 1)
        section_link = self.element(groups[0], ":scope > a")
        self.assertEqual(section_link.get_text(), "Extend")
        self.assertEqual(section_link["href"], "#chapter-0")
        self.assertEqual(
            [a.get_text() for a in groups[0].select(":scope > ol a")],
            ["Creating test libraries", "Libdoc"],
        )
        self.assertEqual(
            [a["href"] for a in groups[0].select(":scope > ol a")],
            ["#chapter-1", "#chapter-2"],
        )
        self.assertFalse(self.element(document, "#article-0 h1").has_attr("aria-level"))
        self.assertEqual(self.element(document, "#article-1 h1")["aria-level"], "2")
        self.assertEqual(self.element(document, "#article-1 h2")["aria-level"], "3")
        self.assertTrue(
            all(
                document.select_one(str(a["href"]))
                for a in document.select(".pdf-contents a")
            )
        )

    def test_merged_section_overview_is_not_duplicated_or_replaced_by_a_child_index(
        self,
    ):
        overview = SimpleNamespace(
            title="Extend",
            url="extend/",
            ancestors=[],
            file=SimpleNamespace(src_uri="extend/index.md"),
            content="<h1>Extend</h1>",
            is_page=True,
            is_index=True,
            is_section=True,
            children=[],
        )
        child = SimpleNamespace(
            title="Libdoc",
            url="extend/libdoc/",
            ancestors=[overview],
            file=SimpleNamespace(src_uri="extend/libdoc/index.md"),
            content="<h1>Libdoc</h1>",
            is_page=True,
            is_index=True,
            is_section=False,
        )
        overview.children = [child]
        articles = pdf._articles(Path(), [overview, child])
        self.assertEqual([entry["section"] for entry in articles], ["Extend", "Extend"])
        self.assertEqual([entry["section_index"] for entry in articles], [True, False])
        contents = BeautifulSoup(pdf._contents(articles), "html.parser")
        self.assertEqual(
            [a.get_text() for a in contents.select(".pdf-toc-section > a")], ["Extend"]
        )
        self.assertEqual(
            [a.get_text() for a in contents.select(".pdf-toc-chapter > a")], ["Libdoc"]
        )

    def test_cross_chapter_fragments_and_shared_ids(self):
        document = self.document(
            (
                "syntax/",
                """<article>
                    <h1 id="overview">Syntax</h1>
                    <p id="same">Syntax details</p>
                    <a href="../api/index.html#same">API heading</a>
                    <a href="#overview">This chapter</a>
                </article>""",
            ),
            (
                "api/",
                """<article>
                    <h1 id="same">API</h1>
                    <a href="../syntax/">Syntax chapter</a>
                </article>""",
            ),
        )
        ids = [node["id"] for node in document.select("[id]")]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(
            [(link.get_text(), link["href"]) for link in document.select("main a")],
            [
                ("API heading", "#chapter-1"),
                ("This chapter", "#chapter-0"),
                ("Syntax chapter", "#chapter-0"),
            ],
        )
        self.assertEqual(self.element(document, "#chapter-1").name, "h1")
        for link in document.select('a[href^="#"]'):
            self.element(document, str(link["href"]))
            self.assertIsNone(link.select_one(".rf-external-link"))

    def test_duplicate_id_reports_source_page(self):
        with self.assertRaisesRegex(
            ValueError, "Duplicate ID 'same' in syntax/index.md"
        ):
            self.document(
                (
                    "syntax/",
                    '<article><h1 id="same">Syntax</h1>'
                    '<p id="same">Duplicate</p></article>',
                )
            )

    def test_collects_resolved_page_content_before_theme_rendering(self):
        page = SimpleNamespace(
            url="",
            ancestors=[],
            is_section=False,
            content='<p><a href="other/">Resolved link</a></p>',
            title="Manual",
            file=SimpleNamespace(src_uri="index.md"),
        )
        with TemporaryDirectory() as directory:
            articles = pdf._articles(Path(directory), [page])
        article = articles[0]["article"]
        self.assertEqual(self.element(article, "h1").get_text(), "Manual")
        self.assertEqual(self.element(article, "a")["href"], "other/")

    def test_reuses_built_article_when_incremental_build_skips_page(self):
        with TemporaryDirectory() as directory:
            site = Path(directory)
            (site / "index.html").write_text(
                "<nav>Website navigation</nav>"
                '<article class="md-content__inner md-typeset">'
                "<h1>Manual</h1><p>Article content</p></article>",
                encoding="utf-8",
            )
            page = SimpleNamespace(
                url="",
                title="Manual",
                ancestors=[],
                is_section=False,
                content=None,
                file=SimpleNamespace(src_uri="index.md", dest_uri="index.html"),
            )
            articles = pdf._articles(site, [page])
            self.assertEqual(len(articles), 1)
            self.assertIn("Article content", articles[0]["article"].get_text())
            self.assertNotIn("Website navigation", articles[0]["article"].get_text())

    def test_library_overview_is_included_without_keyword_reference_pages(self):
        overview = SimpleNamespace(
            url="libraries/",
            title="Libraries",
            ancestors=[],
            is_section=False,
            content='<h1>Libraries</h1><a href="BuiltIn.html#Log">BuiltIn</a>',
            file=SimpleNamespace(src_uri="libraries/index.md"),
        )
        pages = [
            overview,
            SimpleNamespace(file=SimpleNamespace(src_uri="libraries/BuiltIn.md")),
            SimpleNamespace(file=SimpleNamespace(src_uri="api/index.md")),
        ]
        with TemporaryDirectory() as directory:
            articles = pdf._articles(Path(directory), pages)
            self.assertEqual(len(articles), 1)
            self.assertEqual(articles[0]["url"], "libraries/")
            document = BeautifulSoup(
                pdf._document(
                    articles,
                    "http://localhost/",
                    "https://example.org/manual/dev/",
                    "dev",
                ),
                "html.parser",
            )
            link = next(
                a for a in document.select("a[href]") if a.get_text() == "BuiltIn"
            )
            self.assertEqual(
                link["href"],
                "https://example.org/manual/dev/libraries/BuiltIn.html#Log",
            )

    def test_hidden_content_images_and_external_resources(self):
        document = self.document(
            (
                "extend/libdoc/",
                """<article><h1>Libdoc</h1>
          <details><summary>Details</summary><p hidden>Essential content</p></details>
          <img src="example.png" loading="lazy">
          <img class="twemoji" src="https://cdn.example/flag.svg"
            title=":py:" alt="flag">
          <a href="ExampleLibrary.py#example">Source</a>
          <a href="https://python.org/">Python</a>
          <a class="headerlink" href="#missing"><span>Permalink</span></a></article>""",
            )
        )
        self.assertTrue(self.element(document, "details").has_attr("open"))
        self.assertFalse(document.select("main [hidden]"))
        image = self.element(document, "img")
        self.assertEqual(
            image["src"], "http://127.0.0.1:1234/extend/libdoc/example.png"
        )
        self.assertNotIn("loading", image.attrs)
        self.assertIn(":py:", document.get_text())
        self.assertEqual(len(document.select("img")), 1)
        links = {link.get_text(): link["href"] for link in document.select("a[href]")}
        self.assertEqual(
            links["Source"],
            "https://example.org/manual/dev/extend/libdoc/ExampleLibrary.py#example",
        )
        self.assertEqual(links["Python"], "https://python.org/")
        self.assertNotIn("Permalink", links)

    def test_all_tabs_and_accessibility_references_survive(self):
        document = self.document(
            (
                "",
                """<article><h1>Manual</h1>
          <table><tr><th id="argument">Argument</th>
            <td headers="argument">value</td></tr></table>
          <div class="tabbed-set"><input type="radio">
            <div class="tabbed-labels"><label>Python</label><label>Robot</label></div>
            <div class="tabbed-content">
              <div class="tabbed-block"><pre>    Python code</pre></div>
            <div class="tabbed-block"><pre>    Robot code</pre></div></div></div>
          </article>""",
            )
        )
        self.assertEqual(
            [p.get_text() for p in document.select(".pdf-tab-title")],
            ["Python", "Robot"],
        )
        self.assertEqual(
            self.element(document, "td")["headers"], ["chapter-0--argument"]
        )
        self.assertEqual(
            [p.get_text() for p in document.select("pre")],
            ["    Python code", "    Robot code"],
        )
        self.assertFalse(document.select("input, .tabbed-labels"))

    def test_normal_previews_do_not_generate_or_link_a_pdf(self):
        config = SimpleNamespace(extra={})
        with patch.dict("os.environ", {}, clear=True):
            pdf.on_config(config)
            pdf.on_template_context({}, config=config)
        self.assertFalse(config.extra["manual_pdf"]["enabled"])

    def test_pdf_can_be_generated_independently_of_website_api_pages(self):
        for environment in (
            {"GENERATE_PDF": "1"},
            {
                "GENERATE_API_DOCS": "1",
                "GENERATE_PDF": "1",
                "DO_NOT_GENERATE_API_DOCS": "1",
            },
        ):
            with (
                self.subTest(environment=environment),
                patch.dict("os.environ", environment, clear=True),
            ):
                config = SimpleNamespace(extra={})
                pdf.on_config(config)
                self.assertTrue(config.extra["manual_pdf"]["enabled"])

    def test_mismatched_tab_labels_and_content_fail_instead_of_losing_content(self):
        for label_count, block_count in ((1, 2), (2, 1)):
            with self.subTest(labels=label_count, blocks=block_count):
                labels = "<label>Example</label>" * label_count
                blocks = (
                    '<div class="tabbed-block">Essential content</div>' * block_count
                )
                source = (
                    '<article><h1>Manual</h1><div class="tabbed-set">'
                    f'<div class="tabbed-labels">{labels}</div>'
                    f'<div class="tabbed-content">{blocks}</div></div></article>'
                )
                with self.assertRaises(ValueError):
                    self.document(("", source))

    def test_omitted_api_links_point_to_online_reference(self):
        document = self.document(
            (
                "syntax/",
                """<article>
                    <h1>Syntax</h1>
                    <a href="../api/robot/api/#robot.api">Python API</a>
                </article>""",
            )
        )
        link = self.element(document, "main a")
        self.assertEqual(
            link["href"], "https://example.org/manual/dev/api/robot/api/#robot.api"
        )
        self.assertIsNotNone(link.select_one(".rf-external-link"))
        self.assertEqual(
            self.element(document, ".pdf-online-reference a:last-child")["href"],
            "https://example.org/manual/dev/api/",
        )

    def test_version_and_reference_links_use_published_version(self):
        with TemporaryDirectory() as directory:
            config = SimpleNamespace(
                site_dir=directory,
                extra={"manual_site_url": "https://example.org/manual/"},
            )

            def write_pdf(site, pages, output, version, online_url):
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_bytes(b"PDF fixture")

            context = {"nav": SimpleNamespace(pages=[])}
            for deployment, label, site_url in (
                (None, "Development edition", "https://example.org/manual/"),
                (None, "Development edition", "http://localhost:8000/manual/"),
                ("dev", "Development edition", "https://example.org/manual/latest/"),
                ("7.5", "Version 7.5", "https://example.org/manual/latest/"),
            ):
                with self.subTest(deployment=deployment, site_url=site_url):
                    config.site_url = site_url
                    environment = {"GENERATE_PDF": "1"}
                    if deployment:
                        environment["MIKE_DOCS_VERSION"] = deployment
                    with patch.dict("os.environ", environment, clear=True):
                        pdf.on_config(config)
                        with patch.object(
                            pdf, "generate_pdf", side_effect=write_pdf
                        ) as generate:
                            pdf.on_template_context(context, config=config)
                            self.assertEqual(
                                config.extra["manual_pdf"]["size"], "0.0 MB"
                            )
                            pdf.on_template_context(context, config=config)
                    generate.assert_called_once()
                    self.assertEqual(generate.call_args.args[-2], label)
                    filename = f"robot-framework-manual-{deployment or 'dev'}.pdf"
                    self.assertEqual(
                        config.extra["manual_pdf"]["url"], f"downloads/{filename}"
                    )
                    self.assertEqual(
                        generate.call_args.args[2],
                        Path(directory) / "downloads" / filename,
                    )
                    self.assertEqual(
                        generate.call_args.args[-1],
                        f"https://example.org/manual/{deployment or 'dev'}/",
                    )
                    base_path = f"/manual/{deployment}/" if deployment else "/manual/"
                    self.assertEqual(
                        config.extra["manual_pdf"]["static_url"],
                        f"{base_path}downloads/{filename}",
                    )


if __name__ == "__main__":
    unittest.main()
