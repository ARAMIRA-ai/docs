"""Keep internal notes out of the published site.

Pages carry open questions as HTML comments (<!-- TODO ... -->, <!-- DRAFT ... -->).
Markdown passes comments through to the HTML, where anyone can read them with
"view source". This hook removes them, and any list item left empty, before
the page is rendered.
"""
import re

_NOTE = re.compile(r"[ \t]*<!--\s*(TODO|DRAFT)\b.*?-->", re.S)
_EMPTY_ITEM = re.compile(r"^[ \t]*[-*][ \t]*\n", re.M)


def on_page_markdown(markdown, **kwargs):
    markdown = _NOTE.sub("", markdown)
    return _EMPTY_ITEM.sub("", markdown)
