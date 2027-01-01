"""Prepare disposable Classic and Material fallback trees after S7 parity."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil

# Root-relative and dot-relative URLs emitted by the two reviewed templates.
ASSET = re.compile(rb'(?:src|href)="[./]*((?:assets|styles|search)/[^"]+)"')
MAIN = re.compile(r"assets/stylesheets/main\.[a-f0-9]+\.min\.css")
EXTRAS = {"styles/s3.js", "styles/s3.css"}


def inventory(root):
    """Fingerprint every file, including the original HTML and discovery files."""
    result = {}
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink in {root.name}: {path.relative_to(root)}")
        if path.is_file():
            result[path.relative_to(root).as_posix()] = sha256(path.read_bytes()).hexdigest()
    return result


def digest(files):
    return sha256(json.dumps(files, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def dependencies(root, files):
    """Include lazy worker dependencies even when no HTML tag requests them."""
    paths = {name for name in files if name.startswith(("search/", "assets/javascripts/workers/"))
             and not name.endswith(".map")}
    for name in files:
        if name.endswith(".html"):
            paths.update(match.decode() for match in ASSET.findall((root / name).read_bytes()))
    if paths - files.keys():
        raise ValueError(f"Missing local assets: {sorted(paths - files.keys())}")
    return paths


def carry(source, target, needed, classic_source):
    """Only keep the reviewed resources needed by already cached documents."""
    missing = needed - target.keys()
    expected = {name for name in needed if MAIN.fullmatch(name)}
    if len(expected) != 1 or missing != expected | (EXTRAS if classic_source else set()):
        raise ValueError(f"Review the changed asset set: {sorted(missing)}")
    if classic_source:
        license_path = "assets/material-LICENSE.txt"
        if license_path not in source:
            raise ValueError("Missing Material license in Classic")
        if license_path not in target:
            missing.add(license_path)
    return {name: source[name] for name in sorted(missing)}


def cached_assets():
    """Keep immutable dependencies referenced by tabs from the S13 switch."""
    return json.loads(Path(__file__).with_name("cached-assets.json").read_bytes())


def stage(material, classic, output):
    roots = (material.resolve(), classic.resolve())
    if output.is_symlink():
        raise ValueError("Use a fresh destination")
    output = output.resolve()
    if any(output.is_relative_to(path) for path in (*roots, Path(__file__).resolve().parents[2])):
        raise ValueError("Use a new scratch directory outside both sites and the checkout")
    for root in roots:
        for name in ("index.html", "404.html", "sitemap.xml", "search/search_index.json"):
            if not (root / name).is_file():
                raise ValueError(f"Incomplete input: {name}")
    a, b = map(inventory, roots)
    if {n for n in a if n.endswith(".html")} != {n for n in b if n.endswith(".html")}:
        raise ValueError("Different HTML routes")
    if a["index.html"] == b["index.html"] or a["sitemap.xml"] != b["sitemap.xml"]:
        raise ValueError("Expected distinct renderers and a shared sitemap")
    changed = sorted(name for name in a.keys() & b.keys()
                     if name.startswith(("assets/", "styles/", "search/")) and a[name] != b[name])
    if changed:
        raise ValueError(f"Cache collision at shared paths: {changed}")
    forward = carry(a, b, dependencies(material, a), False)
    backward = carry(b, a, dependencies(classic, b), True)
    pins = cached_assets()
    output.mkdir()
    report = {}
    for label, site, prior, files, extra in (
        ("classic", classic, material, b, forward),
        ("rollback", material, classic, a, backward),
    ):
        dest = output / label
        shutil.copytree(site, dest)
        for name in extra:
            shutil.copy2(prior / name, dest / name)
        staged = inventory(dest)
        for name, expected in pins.items():
            if staged.get(name) != expected:
                raise ValueError(f"Missing or changed cached asset for {label}: {name}")
        if staged != files | extra:
            raise ValueError(f"Staged bytes differ for {label}")
        report[label] = dict(original=digest(files), staged=digest(files | extra),
                             files=len(files), retained=extra)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("material", "classic", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    print(json.dumps(stage(args.material, args.classic, args.output), indent=2))
