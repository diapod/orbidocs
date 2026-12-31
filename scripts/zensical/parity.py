"""Compare rendered URLs, public fragments and their heading targets on identical input."""

import argparse
from collections import Counter
from filecmp import cmp
from html.parser import HTMLParser
import json
from pathlib import Path
import re

from baseline import fingerprint
from check_locales import check_pages
from node_links import read_pin

TOGGLE = re.compile(r"__nav_[0-9]+(?:_[0-9]+)*")


def menu_control(tag, attrs):
    """Track actual theme controls separately, never an author's matching prefix."""
    classes = (attrs.get("class") or "").split()
    if tag == "input" and attrs.get("type") == "checkbox" and "md-nav__toggle" in classes:
        return bool(TOGGLE.fullmatch(attrs["id"]))
    target = attrs.get("for") or ""
    return (tag == "label" and "md-nav__link" in classes and TOGGLE.fullmatch(target)
            and attrs["id"] == target + "_label")


class Targets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.entries = {}
        self.controls = set()
        self.heading = None
        self.text = []

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        ident = fields.get("id")
        if ident and menu_control(tag, fields):
            if ident in self.controls:
                raise ValueError(f"Duplicate navigation control: {ident}")
            self.controls.add(ident)
            return
        names = {ident}
        if tag == "a":
            names.add(fields.get("name"))
        for name in filter(None, names):
            self.entries.setdefault(name, []).append((tag, ""))
        if ident and tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.heading = tag, ident
            self.text = []

    def handle_data(self, data):
        if self.heading:
            self.text.append(data)

    def handle_endtag(self, tag):
        if self.heading and tag == self.heading[0]:
            key = self.heading[1]
            self.entries[key][-1] = (tag, " ".join("".join(self.text).split()))
            self.heading = None


def inventory(site):
    entries = {}
    menus = {}
    counts = Counter()
    for path in sorted(site.rglob("*.html")):
        page = Targets()
        page.feed(path.read_text(encoding="utf-8"))
        page.close()
        route = "/" + path.relative_to(site).as_posix()
        if path.name == "index.html":
            route = route.removesuffix("index.html")
        if page.controls.intersection(page.entries):
            raise ValueError(f"Menu obscures public fragment on {route}")
        entries[route] = page.entries
        menus[route] = sorted(page.controls)
        counts.update(pages=1, controls=len(page.controls), anchors=len(page.entries),
                      repeated=sum(len(items) > 1 for items in page.entries.values()),
                      headings=sum(bool(items[0][1]) for items in page.entries.values()))
    if "/" not in entries:
        raise ValueError(f"Missing home page in {site}")
    return entries, dict(counts, sha256=fingerprint(entries), menu_sha256=fingerprint(menus))


def compatible(name, prior, current):
    if prior == current:
        return True
    # Material repeats a static filter in the header and drawer. The original
    # ID still resolves to the first filter. Classic names the second separately.
    if name == "orbiplex-logo-rough":
        return prior == [("filter", "")] * 2 and current == [("filter", "")]
    additions = {"__skip": "a", "__toc": "input", "orbiplex-logo-rough-drawer": "filter"}
    return prior is None and name in additions and current == [(additions[name], "")]


def compare(reference, candidate):
    old, before = inventory(reference)
    new, after = inventory(candidate)
    if old.keys() != new.keys():
        raise ValueError(f"HTML routes changed: {sorted(old.keys() ^ new.keys())[:5]}")
    if before["menu_sha256"] != after["menu_sha256"]:
        raise ValueError("Navigation control identifiers changed")
    if after["repeated"]:
        raise ValueError("Ambiguous fragment in Classic")
    changed = [route + "#" + name for route, fields in old.items()
               for name in sorted(fields.keys() | new[route].keys())
               if not compatible(name, fields.get(name), new[route].get(name))]
    if changed:
        raise ValueError(f"{len(changed)} changed fragments: {changed[:8]}")
    additions = Counter(name for route in old for name in new[route].keys() - old[route].keys())
    return {"material": before, "classic": after, "added": additions}


def check_sites(reference, candidate):
    if reference.resolve() == candidate.resolve():
        raise ValueError("Compare two independent site directories")
    for path in ("sitemap.xml", "search/search_index.json", "search/inflection/manifest.json"):
        if not cmp(reference / path, candidate / path, shallow=False):
            raise ValueError(f"Different build input or artifact: {path}")
    revision, _ = read_pin()
    pages = check_pages(reference, candidate, revision)
    if not pages["nav"] or not pages["diagrams"]:
        raise ValueError("Empty navigation or diagrams")
    return dict(compare(reference, candidate), navigation=pages)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    print(json.dumps(check_sites(args.reference, args.candidate), indent=2))
