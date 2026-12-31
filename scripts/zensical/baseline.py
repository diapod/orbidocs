"""Fingerprint published routes and anchors. Use the same parser as the link gate."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_published_links import Page


def inventory(site):
    pages = {}
    for path in sorted(site.rglob("*.html")):
        name = path.relative_to(site).as_posix()
        url = "/" + name
        if name == "index.html" or name.endswith("/index.html"):
            url = url[:-len("index.html")]
        page = Page()
        page.feed(path.read_text(encoding="utf-8"))
        page.close()
        pages[url] = sorted(page.anchors)
    return pages


def fingerprint(rows):
    encoded = json.dumps(rows, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(encoded.encode()).hexdigest()


def summary(pages):
    languages = Counter()
    for path in pages:
        prefix = path.split("/")[1]
        languages[prefix if prefix in ("cs", "pl") else "root"] += 1
    return dict(pages=len(pages), routes=dict(languages), routes_sha256=fingerprint(sorted(pages)),
                anchors=sum(map(len, pages.values())), inventory_sha256=fingerprint(pages))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("output", type=Path, help="New directory for the inventory")
    args = parser.parse_args()
    index = (args.site / "search/search_index.json").read_bytes()
    if not (args.site / "index.html").is_file():
        parser.error("build the multilingual site first")
    args.output.mkdir()
    pages = inventory(args.site)
    data = dict(**summary(pages), search_bytes=len(index),
                search_sha256=hashlib.sha256(index).hexdigest(),
                entries=len(json.loads(index)["docs"]))
    (args.output / "inventory.json").write_text(json.dumps(pages, ensure_ascii=False))
    result = json.dumps(data, sort_keys=True, indent=2) + "\n"
    (args.output / "material.json").write_text(result)
    print(result)


if __name__ == "__main__":
    main()
