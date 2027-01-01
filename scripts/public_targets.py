"""Capture and enforce historical publication paths independently of current links."""

import argparse
import gzip
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re

MANIFEST = Path(__file__).with_name("public-targets.json.gz")
# Digest of the uncompressed canonical inventory, independent of zlib.
SHA256 = "382df8f2f26050697d2949e067d7b74e221c3061f9d45b9c9f0a6fb9514968aa"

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


def read_manifest():
    data = gzip.decompress(MANIFEST.read_bytes())
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("Review the public target inventory and revision before replacing it")
    return json.loads(data)


def check_history(history, files, pages):
    """Check exact paths and unambiguous fragments even on unlinked pages."""
    errors = []
    for path, names in history["pages"].items():
        if path not in pages:
            errors.append(f"Missing historical page /{path}")
            continue
        for name in names:
            hits = pages[path].get(name, [])
            if name == "orbiplex-logo-rough" and hits == [("filter", "")] * 2:
                continue  # Material's repeated static filter, as in parity.compatible.
            if len(hits) != 1:
                errors.append(f"Expected one historical target /{path}#{name}, got {len(hits)}")
    errors.extend(f"Missing historical file /{path}" for path in history["files"] if path not in files)
    if not errors:
        print(f"Preserved {len(history['pages'])} pages, "
              f"{sum(map(len, history['pages'].values()))} fragments and "
              f"{len(history['files'])} files from {history['revision']}.")
    return errors


def capture(site, revision, output):
    if not re.fullmatch("[0-9a-f]{40}", revision) or not (site / "index.html").is_file():
        raise ValueError("Supply the full public revision and a built multilingual site")
    pages, files = {}, []
    for file in sorted(site.rglob("*")):
        if not file.is_file():
            continue
        path = file.relative_to(site).as_posix()
        if path.endswith(".html"):
            page = Targets()
            page.feed(file.read_text(encoding="utf-8"))
            page.close()
            pages[path] = sorted(page.entries)
        elif not path.startswith("assets/"):
            files.append(path)
    data = json.dumps(dict(revision=revision, pages=pages, files=sorted(files)),
                      ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    with output.open("xb") as target:
        with gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as stream:
            stream.write(data)
    print(hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Capture a reference from a separate public build")
    parser.add_argument("site", type=Path)
    parser.add_argument("revision")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    capture(args.site, args.revision, args.output)
