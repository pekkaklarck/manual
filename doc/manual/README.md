# Manual maintenance

Start with the [main README](../../README.md#setting-up-development-environment)
to install dependencies and run the manual locally.

## Generated content

Edit the [language definitions](../../src/robot/conf/languages.py) to update
translations. `properdocs build` and `properdocs serve` use the
[translation generator](docs/appendix/update_translations.py) to populate the
translations appendix and built-in language list. Run the script with Python
and `--output-dir OUTPUT` to export the Markdown to a directory outside `docs/`.

The build copies the installation page from [INSTALL.md](../../INSTALL.md) and
generates [standard library references](docs/libraries/generate.py) with Libdoc.
The [API generator](docs/api/generate.py) creates the Python API reference and
its navigation from `src/robot` when `GENERATE_API_DOCS=1` is set.
`GENERATE_PDF=1` exports the [manual PDF](#manual-pdf).
Both options are off by default and enabled by the publishing workflows.

## Manual PDF

Follow the [local PDF setup](../../README.md#generate-the-manual-pdf)
to install Chromium and enable the export.

Set `MANUAL_PDF_BROWSER_CHANNEL` to `chrome` or `msedge` to use an installed
browser. Restart `properdocs serve` after changing environment variables or
editing the [PDF hook](pdf.py).

The hook writes `downloads/robot-framework-manual-<version>.pdf` in the site
directory, using `dev` for local builds. The left navigation shows the download
and its size. Library keyword and Python API references are linked online.
Print styles live in [pdf.css](docs/assets/pdf.css).

Run `python -m unittest discover -s doc/manual/tests -v` after changing the
exporter. Use `properdocs build --strict` to check for broken links and anchors.
The pull request workflow runs the tests and strict builds with the default
settings and with both generators enabled. Check the generated PDF contents,
bookmarks, links, tables, examples, and images.

## Theme maintenance

Styles and scripts live in `docs/assets/`, and template overrides live in
`overrides/`. See [properdocs.yml](../../properdocs.yml) for stylesheet order.
Keep `page-toc.css` after `extra.css` so the mobile TOC overrides the shared
disclosure styles. Match Material's `60em` and `76.25em` breakpoints for the
right TOC and primary sidebar. Use the
[highlight generator](docs/assets/generate_highlight_css.py) to update the
syntax highlighting stylesheets.

Last Material compatibility review was for **9.8.1**. When upgrading, compare
the `header.html`, `nav.html`, and `javascripts/outdated.html` partials with
Material's templates and recheck the DOM assumptions in `navigation.js` and
`navigation.css`. Build with API generation enabled. Use a mike preview with
`versions.json` to test the version selector and outdated banner. See the
[header layout decision](https://github.com/pekkaklarck/manual/issues/30).

## Accessibility checks

- Use the keyboard to activate Skip to content and confirm it takes you to the
  article. Check focus visibility and order in the drawer, search, and TOC.
  Confirm focus returns to the opener on Escape and moves to the destination
  heading after a TOC jump or instant navigation. Closed controls should be
  absent from the tab order and screen reader navigation.
- Check text and control contrast in both palettes. Zoom to 200% and verify
  that content and controls remain usable on narrow and wide layouts. Check
  that example tables scroll by keyboard and the mobile TOC works without
  JavaScript.
- With NVDA or VoiceOver, check landmarks, heading order, control names, expanded
  states, and announcements for the current page. For changed content, check
  descriptive link text, informative image alternatives, and table headers.
- For PDF changes, use a PDF reader and screen reader to check reading order,
  heading levels, image alternatives, and table headers.

See [W3C WAI's accessibility checks](https://www.w3.org/WAI/test-evaluate/easy-checks/)
for ways to test the web pages.

## Interactive examples

Keep screenshots, their linked HTML examples, and source files beside the
page's `index.md`. Preserve image widths and relative log/report links. The
bundled examples are snapshots from the
[User Guide source at `7c1c9fb04`](https://github.com/robotframework/robotframework/tree/7c1c9fb04/doc/userguide/src).

Use a descriptive text link below a screenshot to open the example. Set
`data-rf-standalone` on links to bundled files that open outside the manual's
layout. Use `keyword-reference` for Libdoc HTML, `json-spec` for library spec
files, and `interactive-example` for logs and reports. The website uses the
attribute to add the external-link icon and describe the destination.

For inline log tables, follow the markup in [Basic usage](docs/execution/basics.md).
Keep both Material table wrappers, give the scroll region a name and
`tabindex="0"`, and leave a blank line after the HTML block.
