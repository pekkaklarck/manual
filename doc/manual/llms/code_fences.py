"""Make markdownify fence code that contains a fenced block itself.

markdownify, which `llmstxt` uses to convert pages to Markdown, always fences
code with three backticks. An example containing a fenced block (Markdown in a
Python docstring) then ends at its first inner fence. This hook replaces
`MarkdownConverter.convert_pre` to use a fence longer than the longest
backtick run in the code. markdownify is pinned in `requirements.txt` because
of this; check the Libdoc page's Markdown example after raising the pin.
"""

import re

from markdownify import MarkdownConverter

_convert_pre = MarkdownConverter.convert_pre


def _convert_pre_with_safe_fence(self, el, text, parent_tags):
    markdown = _convert_pre(self, el, text, parent_tags)
    longest = max(map(len, re.findall("`{3,}", text)), default=0)
    if longest:
        fence = "`" * (longest + 1)
        start = markdown.index("```")
        end = markdown.rindex("```")
        markdown = f"{markdown[:start]}{fence}{markdown[start + 3:end]}{fence}{markdown[end + 3:]}"
    return markdown


MarkdownConverter.convert_pre = _convert_pre_with_safe_fence
