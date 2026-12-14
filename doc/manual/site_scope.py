"""Set `extra.scope` to the path of `site_url`.

Material stores the palette choice and linked content tabs per `extra.scope`,
by default the root of each version (`/manual/dev/`). The site's path
(`/manual/`) shares them across versions; not `/`, which is shared with every
other site on the same origin. Deriving it keeps `site_url` the only place that
names the path, so moving the site needs no other change. The outdated-version
banner stays per version.
"""

from urllib.parse import urlparse

from mkdocs.plugins import event_priority


@event_priority(100)    # Before `mike` adds the version to `site_url`.
def on_config(config):
    config.extra["scope"] = urlparse(config.site_url).path or "/"
    return config
