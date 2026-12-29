#!/usr/bin/env python3
"""Check local hyperlinks against the files and anchors in the finished site."""

from __future__ import annotations

import argparse
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.anchors: set[str] = set()
        self.links: list[tuple[int, str]] = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if not value:
                continue
            if key == "id" or (key == "name" and tag == "a"):
                self.anchors.add(value)
            elif key == "href" and tag in {"a", "area"}:
                self.links.append((self.getpos()[0], value.strip()))


def check_site(site: Path) -> list[str]:
    # Compare URL paths case-sensitively even on a case-insensitive filesystem.
    files = {f.relative_to(site).as_posix() for f in site.rglob("*") if f.is_file()}
    if "index.html" not in files:
        return [f"{site}: no index.html. Run make html-i18n first."]

    anchors = {}
    pending = []
    errors = []
    count = 0
    for name in sorted(files):
        if not name.endswith(".html"):
            continue
        page = Page()
        page.feed((site / name).read_text(encoding="utf-8"))
        page.close()
        anchors[name] = page.anchors
        for line, href in page.links:
            try:
                url = urlsplit(urljoin("/" + name, href))
            except ValueError as exc:
                errors.append(f"{name}:{line}: invalid link {href!r} ({exc})")
                continue
            if url.scheme or url.netloc:
                continue
            count += 1
            target = unquote(url.path).lstrip("/")
            if target not in files:
                index = target.rstrip("/") + "/index.html" if target else "index.html"
                if index not in files:
                    errors.append(f"{name}:{line}: {href!r} points to missing /{target}")
                    continue
                target = index
            if url.fragment and target.endswith(".html"):
                pending.append((target, unquote(url.fragment), name, line, href))

    for target, fragment, name, line, href in pending:
        if fragment not in anchors[target]:
            errors.append(f"{name}:{line}: {href!r} missing #{fragment} in {target}")
    print(f"Checked {count} local links in {len(anchors)} HTML pages.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", required=True, type=Path)
    errors = check_site(parser.parse_args().site)
    for error in errors:
        print(error, file=sys.stderr)
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
