"""Link previews in the Manual's design, with the version they belong to.

Material's `social` plugin renders a card per page and adds Open Graph and
Twitter tags, which chat and social sites show when a page is linked. This
hook prepares it for the layout `social/manual.yml`:

- The layout directory (`cards_layout_dir`) is relative to properdocs.yml like
  the other paths there, not to the working directory.
- The Manual's own OCR-A and IBM Plex Sans go to the plugin's font cache, so the
  cards use them and nothing is downloaded from Google Fonts.
- `extra.docs_version` is the version mike deploys (`dev`, `7.6`), shown with
  the site name. It is shown for every version, as a release is not built
  again when it stops being the latest. Builds outside mike have none.
- mike's `canonical_version: latest` makes `site_url` point to the latest
  version, which suits the canonical link. A preview shows the version that
  was linked: its `og:url` and image URLs point to that version.
- The plugin writes all tags with `property`, but Twitter cards use `name`.
"""

import os
import re
import shutil

from mkdocs.plugins import event_priority

FONTS = {
    "OCR-A": "OCRA.woff2",
    "IBM Plex Sans": "ibm-plex-sans-var.woff2",    # Variable font; Regular by default.
}
_site_url = None
_preview_url = re.compile(r'(<meta (?:property="og|name="twitter):(?:url|image)" content=")([^"]*)(")')


@event_priority(100)    # Before `mike` adds the version to `site_url`.
def on_config(config):
    global _site_url
    _site_url = config.site_url
    version = os.environ.get("MIKE_DOCS_VERSION")
    config.extra["docs_version"] = version
    plugin = config.plugins.get("material/social")
    if not plugin:
        return config
    social = plugin.config
    config_dir = os.path.dirname(config.config_file_path)
    if not os.path.isabs(social.cards_layout_dir):
        social.cards_layout_dir = os.path.join(config_dir, social.cards_layout_dir)
    # The plugin resolves its cache relative to properdocs.yml, later.
    cache_dir = os.path.join(config_dir, social.cache_dir)
    fonts_dir = os.path.join(config.docs_dir, "assets", "fonts")
    for family, file in FONTS.items():
        target = os.path.join(cache_dir, "fonts", family)
        os.makedirs(target, exist_ok=True)
        shutil.copyfile(os.path.join(fonts_dir, file), os.path.join(target, "Regular.woff2"))
    return config


@event_priority(-100)    # After the `social` plugin has added the tags.
def on_post_page(output, page, config):
    output = output.replace('<meta property="twitter:', '<meta name="twitter:')
    version = config.extra.get("docs_version")
    if not version or not _site_url or not config.site_url:
        return output
    canonical = config.site_url.rstrip("/") + "/"
    own = _site_url.rstrip("/") + f"/{version}/"
    if canonical == own:
        return output

    def replace(match):
        url = match.group(2)
        if url.startswith(canonical):
            url = own + url[len(canonical):]
        return match.group(1) + url + match.group(3)

    return _preview_url.sub(replace, output)
