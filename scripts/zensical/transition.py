"""Stage checked Pages trees including the resources needed by cached documents."""

import argparse
from hashlib import sha256
from importlib.metadata import distribution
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


def destination(output, *sites):
    roots = tuple(root.resolve() for root in sites)
    if output.is_symlink():
        raise ValueError("Use a fresh destination")
    output = output.resolve()
    if any(output.is_relative_to(path) for path in (*roots, Path(__file__).resolve().parents[2])):
        raise ValueError("Use a new scratch directory outside both sites and the checkout")
    for root in roots:
        for name in ("index.html", "404.html", "sitemap.xml", "search/search_index.json"):
            if not (root / name).is_file():
                raise ValueError(f"Incomplete input: {name}")
    output.mkdir()
    return output


def stage_site(site, dest, files, extra, prior):
    shutil.copytree(site, dest)
    for name in extra:
        shutil.copy2(prior / name, dest / name)
    staged = inventory(dest)
    for name, expected in cached_assets().items():
        if staged.get(name) != expected:
            raise ValueError(f"Missing or changed cached asset for {dest.name}: {name}")
    if staged != files | extra:
        raise ValueError(f"Staged bytes differ for {dest.name}")
    return dict(original=digest(files), staged=digest(staged), files=len(files), retained=extra)


def stage_classic(classic, output):
    """Supply the one legacy stylesheet from Classic's pinned search dependency."""
    output = destination(output, classic)
    files = inventory(classic)
    dependencies(classic, files)
    if not (EXTRAS | {"assets/material-LICENSE.txt"}) <= files.keys():
        raise ValueError("Incomplete Classic assets")
    pins = cached_assets()
    missing = pins.keys() - files.keys()
    if len(missing) != 1 or not MAIN.fullmatch(next(iter(missing))):
        raise ValueError("Review the cached Classic asset set")
    css, = missing
    templates = distribution("mkdocs-material").locate_file("material/templates")
    return {"classic": stage_site(classic, output / "classic", files, {css: pins[css]}, templates)}


def stage(material, classic, output):
    output = destination(output, material, classic)
    a, b = map(inventory, (material, classic))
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
    return {
        "classic": stage_site(classic, output / "classic", b, forward, material),
        "rollback": stage_site(material, output / "rollback", a, backward, classic),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("material", "classic", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    print(json.dumps(stage(args.material, args.classic, args.output), indent=2))
