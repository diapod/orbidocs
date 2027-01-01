#!/usr/bin/env python3
"""Check local hyperlinks against the files and anchors in the finished site."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

from public_targets import Targets, check_history, read_manifest


class Page(Targets):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[int, str]] = []

    @property
    def anchors(self):
        return self.entries.keys() | self.controls

    def handle_starttag(self, tag, attrs):
        super().handle_starttag(tag, attrs)
        for key, value in attrs:
            if not value:
                continue
            if key == "href" and tag in {"a", "area"}:
                self.links.append((self.getpos()[0], value.strip()))


def check_site(site: Path, *, history=None, unique_fragments=False) -> list[str]:
    # Compare URL paths case-sensitively even on a case-insensitive filesystem.
    files = {f.relative_to(site).as_posix() for f in site.rglob("*") if f.is_file()}
    if "index.html" not in files:
        return [f"{site}: no index.html. Run make html-i18n first."]

    anchors = {}
    pages = {}
    pending = []
    errors = []
    count = 0
    for name in sorted(files):
        if not name.endswith(".html"):
            continue
        page = Page()
        page.feed((site / name).read_text(encoding="utf-8"))
        page.close()
        pages[name] = page.entries
        anchors[name] = page.anchors
        if page.controls.intersection(page.entries):
            errors.append(f"{name}: navigation control obscures a public fragment")
        if unique_fragments:
            for fragment, entries in page.entries.items():
                if len(entries) > 1:
                    errors.append(f"{name}: ambiguous fragment #{fragment}")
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
    if history is not None:
        errors.extend(check_history(history, files, pages))
    print(f"Checked {count} local links in {len(anchors)} HTML pages.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", required=True, type=Path)
    parser.add_argument("--unique-fragments", action="store_true")
    args = parser.parse_args()
    errors = check_site(args.site, history=read_manifest(), unique_fragments=args.unique_fragments)
    for error in errors:
        print(error, file=sys.stderr)
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
