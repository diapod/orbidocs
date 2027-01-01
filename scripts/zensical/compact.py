"""Trim template indentation in the primary navigation of both static builds."""

import argparse
from pathlib import Path
import re

PRIMARY = b'<nav class="md-nav md-nav--primary"'
LIST = b'<ul class="md-nav__list" data-md-scrollfix>'
END = b'\n  </ul>\n</nav>'
ARTICLE = b'<article class="md-content__inner md-typeset"'  # Fallbacks add lang="en".
# Keep literal examples in TOC labels intact. Leave one line break between
# tags so inline runs stay separated and no whitespace node disappears.
GAPS = re.compile(rb'<code\b.*?</code>|>[ \t]*\n[ \t\r\n]+(?=<)', re.S)
UNKNOWN = re.compile(rb'<(?!/?(?:ul|li|nav|div|input|label|a|span|em|code)(?=[ \t\n>]))')


def compact(page):
    article = page.find(ARTICLE)
    if article < 0:  # HTML files copied as examples have no template.
        return page
    primary = page.find(PRIMARY, 0, article)
    start = page.find(LIST, primary, article)
    end = page.find(END, start, article)
    if min(primary, start, end) < 0:
        raise ValueError("Review primary navigation boundaries")
    menu = page[start:end]
    if UNKNOWN.search(menu):
        # A heading copied into the TOC may use additional inline markup.
        # Keep that menu verbatim rather than constrain the author.
        return page
    trimmed = GAPS.sub(lambda m: m[0] if m[0].startswith(b"<") else b">\n", menu)
    return page[:start] + trimmed + page[end:]


def compact_site(site):
    saved = count = 0
    for path in site.rglob("*.html"):
        if path.is_symlink():
            raise ValueError(f"Unexpected HTML symlink: {path}")
        original = path.read_bytes()
        try:
            result = compact(original)
        except ValueError as exc:
            raise ValueError(f"{path}: {exc}") from exc
        if original != result:
            path.write_bytes(result)
            count += 1
            saved += len(original) - len(result)
    if not count:
        raise ValueError("No navigation compacted. Review the rendered templates")
    print(f"Primary navigation: saved {saved} bytes across {count} HTML files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    compact_site(parser.parse_args().site)
