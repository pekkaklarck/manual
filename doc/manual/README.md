# Manual theme maintenance

The manual uses Material for MkDocs through ProperDocs. Styles and scripts live
in `docs/assets/`; template overrides live in `overrides/`.

## Generated content

`properdocs build` and `properdocs serve` generate the translations appendix
and built-in language list from `src/robot/conf/languages.py`. To export the
populated Markdown separately, run
`python doc/manual/docs/appendix/update_translations.py --output-dir OUTPUT`
from the project root.

The build also copies the installation page from `INSTALL.md`, generates
standard library documentation with Libdoc, and generates the API reference
and its navigation from `src/robot`.

Each standard library gets three files from
[`docs/libraries/generate.py`](docs/libraries/generate.py): the standalone
Libdoc page `libraries/BuiltIn.html`, the spec file `libraries/BuiltIn.json`
and the page `libraries/BuiltIn/`, which shows the Libdoc page in a frame below
the Manual's header ([`overrides/library.html`](overrides/library.html)). The
frame keeps its fragment in the URL (`libraries/BuiltIn/#Log`), follows the
colour scheme and opens relative links to another library's Libdoc page on that
library's page. Libdoc writes links to other libraries as absolute
robotframework.org URLs, which open in the window. The frame loads `theme.css`
and [`assets/frame-colors.css`](docs/assets/frame-colors.css), which maps
Libdoc's colour variables to the Manual's, and gets the Manual's scheme as
`data-md-color-scheme`; it is shown once they apply, without a flash of
Libdoc's own colours. Libdoc pages take up to about 1580px: the navigation
stays beside the frame only where the window has room for both, and is shown
over the frame by the menu button elsewhere. The pages follow the overview page
under "Libraries" in `nav`; a library added to the script needs an entry there
and in the `print-site` `exclude`, which names each page. They are not printed
and not in `llms.txt`.

The standard library docstrings are written for Libdoc, which renders a
library as one document. Their links to keywords, to sections of the library
introduction and to reference link definitions in the library docstring don't
resolve when mkdocstrings renders each docstring alone. The Griffe extension
[`api/libdoc_links.py`](api/libdoc_links.py) rewrites them during the build,
so the docstrings can stay as they are upstream
([#41](https://github.com/pekkaklarck/manual/issues/41)). Run
`python -m unittest discover -s doc/manual/tests` after changing it.

## Build checks

`properdocs build` fails on any warning, such as a broken link or anchor, so
errors cannot be deployed. This includes `mike deploy`, which runs
`properdocs build`. `properdocs serve` only shows the warnings and keeps the
preview running. The [build checks hook](build_checks.py) implements this and
also rejects unknown `data-rf-standalone` kinds. Run
`python -m unittest discover -s doc/manual/tests` after changing it.

## Beta release

While `extra.beta` is set in `properdocs.yml`, every page gets `<meta
name="robots" content="noindex">` and the header shows an "Alpha" badge after the
brand, except on phones in portrait (`overrides/main.html`,
`overrides/partials/header.html`). An announcement bar links to
`extra.beta.feedback` and `extra.beta.user_guide`; readers can dismiss it
(`announce.dismiss`), and printouts hide it. Remove the whole `beta` entry for
the first stable release. A `robots.txt` would not help: it would belong to the
organisation site at the domain root.

## Stylesheets

`properdocs.yml` loads the stylesheets in this order:

1. `fonts.css`: self-hosted fonts.
2. `theme.css`: color ramp and Material palette variables.
3. `highlight-light.css` and `highlight-dark.css`: syntax colors.
4. `navigation.css`: header, tabs, sidebars, drawer and search.
5. `extra.css`: article layout, typography, examples and footer.
6. `page-toc.css`: mobile page TOC.
7. `print.css`: printing and the print page, see [Print page](#print-page).

Keep `page-toc.css` after `extra.css` to override shared disclosure styles.

The dark scheme applies on the screen only: the `slate` blocks in `theme.css`
and `highlight-dark.css` are in `@media screen`, so printing is light in either
scheme. The print block at the end of `theme.css` holds every print colour;
`print.css` uses its tokens. Regenerate the highlight files with
`generate_highlight_css.py`, which writes these media queries. The styles are
`default` for light and `material` for dark.

## Robot Framework lexer

Robot code blocks use the rewritten lexer from
[robotframework/pygmentslexer](https://github.com/robotframework/pygmentslexer),
because the one built into Pygments marks newer syntax such as `Test Tags` or
`VAR` as errors. Version 2.0 is not on PyPI yet, so its wheel lies next to
`requirements.txt`, which installs it by relative path: run `pip install -r
requirements.txt` from the repository root. The plugin registers the alias
`robot`; `extend_pygments_lang` in `properdocs.yml` sends `robotframework`
fences to it too, as Pygments would pick its built-in lexer for that name.

To update, build a wheel with a higher version (pip skips a reinstall of the
same version), replace the file and its line in `requirements.txt`. Once 2.0
is released, require `robotframeworklexer>=2.0` and delete the wheel.

## External links

`external-links.js` adds Material's bundled Octicons external-link symbol to
article text links outside this manual. It runs on `document$`, like the navigation
adapter, and skips links already marked. The template and accessible description
live in `overrides/main.html`; icon size and spacing live in `extra.css`.

The boundary is where the manual is actually served: the current origin and
the root Material resolves from the page's relative `base`, so it also holds in
a local preview or a test deployment. With mike, the folder above that root is
the boundary, so all manual versions stay internal. Other projects on the same
host are external. Email links, image links, code
blocks and navigation controls are excluded. Link targets and existing styles
stay unchanged. Without JavaScript, links keep their normal behavior.

## Navigation

Match Material's breakpoints: `60em` for the right TOC and `76.25em` for the
primary sidebar; use `59.9375em` and `76.1875em` for maximum-width queries.
The root font stays at Material's 20px on any window (Material enlarges it
from `100em`). From `102em` the right TOC widens from 12.1rem to 16rem, where
the window has room for it beside the full 1000px article.

- The header has two rows when the window is at least `50em` wide and `30em`
  high: the logo (to robotframework.org), the "Robot Framework® Manual" link
  to the home page and the controls, then the section tabs; from `76.25em`
  wide always. Narrower or lower windows, such as phones, get one row reading
  "Robot Framework – <chapter>"; below `36em` only "Robot Framework", without
  the print button. `navigation.css` lists the layouts. The tabs are not in
  the first row, where narrower windows cut them off.
- Place the version selector after the title, before the print and theme
  controls. Its host must be the first `.md-header__topic` for Material's
  mike integration.
- The theme toggle uses Octicons for light and dark and a half-filled circle
  (`overrides/.icons/rf/system-theme.svg`) for the system default; a monitor
  icon read as "desktop mode". Material handles system preference and saved
  choices. The toggle cycles through light, dark, and system default. Keep
  palette indices stable to preserve saved choices. `extra.scope` shares the
  choice across versions, so the indices must also match between versions;
  0.5 and later use this order, 0.4 and earlier do not.
- Reinitialize page controls through `document$` after instant navigation.
  Keep labels and the native mobile TOC usable without JavaScript.
- Contain focus only in the open drawer, restore changed `inert` states, and use
  `preventScroll` when focusing drawer panes.
- Focus the destination heading or fragment after instant navigation, preserving
  scroll position. Do not force focus on initial load. After a mobile TOC jump,
  focus the heading before collapsing the TOC.
- Keep `search.highlight` disabled; highlight result previews only. Support Tab
  and arrows through results. Escape returns focus to the search opener or input;
  Tab at either end closes search. Clearing collapsed desktop search must not
  open results.
- Hide closed search controls and results with `visibility`; opacity and size
  alone leave them accessible.

## Print page

[mkdocs-print-site-plugin](https://timvink.github.io/mkdocs-print-site-plugin/)
renders all manual pages into one page at `print_page/`, except the Python API.
The Libraries chapter is included; the Libdoc keyword references it links to
are separate pages, and the library pages showing them are excluded: neither
is printed. Readers print it or save it as a PDF
from the browser; the printer icon in the header (`partials/header.html`)
links to it. The plugin must stay the last one in `properdocs.yml`.

- `print/cover.html` is the head of the print page: on the screen a hint with
  a print button and a loading bar, in print the cover.
  `docs/assets/print-page.js` ends the loading state once the page has loaded,
  also after instant navigation. Printing before that gives a single page
  asking to print again.
- `print/version.py` provides the Robot Framework version for the cover and,
  through `overrides/main.html`, for the page footer of any printout.
- `print/section_pages.py` adds each chapter's contents to the end of its
  section index page and the links back to the contents. The plugin prints
  section index pages itself since 3.0.1
  ([upstream issue](https://github.com/timvink/mkdocs-print-site-plugin/issues/177)).
  The hook wraps internal methods of the plugin's `Renderer`.
- `print/site_navigation.py` removes the style the plugin adds to hide the
  tabs, search and navigation sidebar, so the print page looks like the other
  pages. It fails the build if the plugin no longer adds that style. It also
  adds the pages' h2 and h3 headings to the table of contents in the right
  sidebar, which the plugin builds from the navigation only, by wrapping the
  plugin's `Renderer.write_combined`. The printed contents stay as they are.
- `docs/assets/print.css` sets the margins and footer with `@page`, sets off
  code blocks and callouts with lines, tightens spacing, and numbers code
  lines in front of each line so they stay with wrapped lines. The contents,
  the chapter contents and the links back are print only. The paper size is
  the reader's choice; the cover fills the page on any size.

Page margin boxes, and so the footer with page numbers, need Chrome or Edge.
Chromium does not support `target-counter()`, so the contents have no page
numbers.

The plugin is pinned to its minor version in `requirements.txt`, as the hooks
depend on its internals. After raising the pin, check the print page: the
cover on page 1, the chapter introductions with their contents, Install, the
links back, the tabs and search in the header, and the headings in the right
sidebar.

## llms.txt

[mkdocs-llmstxt](https://github.com/pawamoy/mkdocs-llmstxt) writes
[`llms.txt`](https://llmstxt.org/), `llms-full.txt` and a Markdown version of
each page (`syntax/tests/index.md` next to `syntax/tests/index.html`). It
converts the rendered HTML, so generated pages are included. It has the
pages of the print page, without the API reference and the Libdoc keyword
references; the cover and the chapter contents are print only.

- `llms/llmstxt.py` builds the `llms.txt` sections from the top-level `nav:`
  entries, so a new page needs no extra configuration, and leaves out what
  the `print-site` plugin's `exclude` leaves out. It sets the base URL of the
  absolute links to the mike version being deployed; the canonical URLs of
  the HTML pages point to `latest/`.
- `llms/code_fences.py` makes markdownify use a longer fence for code that
  contains a fenced block. It replaces a markdownify method, so markdownify
  is pinned in `requirements.txt`; after raising the pin, check the Markdown
  example on the Libdoc page.
- `llms/preprocess.py` cleans up each page before the conversion: admonitions
  become quotes with a bold title, definition lists become lists with a bold
  term (markdownify turns their second paragraph into a code block), and
  links with a fragment point to the Markdown page (or the HTML page for the
  API reference).
- `pymdownx.highlight` has `pygments_lang_class` on; without it the line
  number tables have no language and the fences in the Markdown none either.
- `overrides/main.html` adds `<link rel="alternate" type="text/markdown">` to
  each page that has a Markdown version.
- The release workflow copies `llms.txt` and `llms-full.txt` of the released
  version to the root of `gh-pages`, where tools look for them, and pushes
  that separately from the deploy. Until the first release, only the version
  directories have them. Both docs workflows share a `concurrency` group, as
  both push to `gh-pages`.

To check a change, build and read `site/llms.txt`, `site/llms-full.txt` and a
few pages' `index.md`: code fences with their language, callouts, tables and
links.

## Link previews

Chat and social sites show a title, a description and an image when a page is
linked. Material's `social` plugin renders the image, a card per page, and adds
the Open Graph and Twitter tags, with the layout
[`social/manual.yml`](social/manual.yml): the Manual's black header colours
and accent, OCR-A for the name and title, IBM Plex Sans for the description. Logo, name,
title and description are centred in the middle square of the card, which
Slack and other sites crop previews to. API module names show their package
small above the module.
The hook [`social_cards.py`](social_cards.py) copies these fonts to the
plugin's cache (`.cache/plugin/social/fonts/`), so nothing is downloaded, and
sets `extra.docs_version` to the version mike deploys. The cards and titles
show it after the site name ("Variables - Robot Framework Manual 7.6"), on
every version, as a release is not built again once it is no longer the
latest. mike's `canonical_version: latest` points `site_url` to the latest
version; the hook points `og:url` and the image URLs of each version to that
version, so a preview shows what was linked.

Each page has a `description` in its front matter, one sentence on what it
covers; it is the preview's description and the page's `<meta
name="description">`. The generated pages get theirs from their scripts
(`install/generate.py`, `api/generate.py`, `libraries/generate.py`). A new page
needs one as well, or it falls back to `site_description`.

## Rendered log examples

HTML log tables in `execution/basics.md` and `extend/libraries.md` need both
Material wrappers (`md-typeset__scrollwrap` and `md-typeset__table`), a region name,
and `tabindex="0"` on the scroll wrapper. Leave a blank line after HTML blocks.

## Example page bundles

Keep example HTML, images, and source files beside their page's `index.md`.

Give screenshots and diagrams a figure caption with a `/// caption` block
directly below the image. The caption says what the figure shows; the alt text
describes what is visible in the image, so the two don't repeat each other.
Put a descriptive text link to an interactive example on its own line at the
end of the caption, after a `<br>`:

```markdown
![QuickStart log with test statistics …](log_passed.png){ width="500" }
/// caption
An example of beginning of a log file.<br>
[Open the example log for a passing test](log_passed.html){data-rf-standalone="interactive-example"}
///
```

Set `data-rf-standalone` on links to bundled files that open outside the manual's
layout. Use `keyword-reference` for Libdoc HTML, `json-spec` for library spec
files, and `interactive-example` for logs and reports. The kinds and their
accessible descriptions are defined in `extra.standalone_links` in
[properdocs.yml](../../properdocs.yml); the build fails on any other kind. The website uses the
attribute to open the link in a new tab, add the external-link icon and
describe the destination.
Preserve the source's display widths with image attributes such as
`{ width="500" }`; the theme scales images down on smaller screens. Keep log/report
companion links relative to the same bundle.

The Libdoc and execution artifact examples come from the
[User Guide source at `7c1c9fb04`](https://github.com/robotframework/robotframework/tree/7c1c9fb04/doc/userguide/src).
They are snapshots illustrating the accompanying screenshots; their generated
HTML does not need to be regenerated during ordinary documentation builds.

## Upgrading Material

Last compatibility review: Material **9.8.1**. See the
[header layout decision](https://github.com/pekkaklarck/manual/issues/30).

Compare `partials/header.html`, `partials/nav.html` and `partials/javascripts/outdated.html`
with the installed templates. Our header adds the link to the print page; our nav shows
the drawer's logo without the link to robotframework.org. Preserve the
outdated banner's URL base. Check DOM assumptions in `navigation.js` and selectors
and offsets in `navigation.css`.

Run `properdocs build` with API generation enabled. Use a mike preview with
`versions.json` to check version controls and the outdated banner.
Update the reviewed version above after completing these checks.

## Verification

Check both palettes at mobile, tablet and desktop widths, including long articles
and nested API pages:

- Header controls, version menu, long titles and resizing across breakpoints.
- Keyboard order, visible focus, drawer exits and search navigation.
- Current-page markers, TOC jumps and focus after instant navigation.
- Example scrolling and code/line-number alignment at larger text sizes.
- With NVDA or VoiceOver: landmarks, control names, roles, expanded states and
  reading order. Hidden controls must be unavailable; Skip to content must reach
  the article. Material places the desktop right TOC before the article in the DOM.

Lighthouse and browser checks do not replace screen reader testing.
