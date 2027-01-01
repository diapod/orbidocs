"""Build the multilingual Classic site from staged sources, without a reference site."""

from collections import Counter
from importlib.metadata import version
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from assemble import assemble
from check_locales import check
from compact import compact_site
from deploy import deploy
from legacy_fragments import install_aliases
from localized import render_locales
from node_links import read_pin, targets

ROOT = Path(__file__).resolve().parents[2]
STAGE = ROOT / "build/i18n-docs"
SITE = ROOT / "output/html-zensical"


def check_environment():
    for name in ("requirements.txt", "requirements-build.txt"):
        for line in Path(__file__).with_name(name).read_text().splitlines():
            if line.startswith(("#", "-r ")) or not line:
                continue
            package, expected = line.split("==")
            if version(package) != expected:
                raise ValueError(f"Expected {line}. Run make zensical-env")


def install(candidate, site):
    """Stage on the destination filesystem. Preserve a previous build on failure."""
    if site.is_symlink() or (site.exists() and not (site / "styles/s3.js").is_file()):
        raise ValueError(f"Refusing to replace an unexpected output: {site}")
    site.parent.mkdir(parents=True, exist_ok=True)
    previous = site.with_name("." + site.name + ".previous")
    if previous.exists() or previous.is_symlink():
        raise ValueError(f"Review interrupted installation at {previous}")
    with TemporaryDirectory(dir=site.parent, prefix=".zensical-") as tmp:
        ready = Path(tmp) / "ready"
        shutil.move(candidate, ready)
        if site.exists():
            site.rename(previous)
        try:
            ready.rename(site)
        except BaseException:
            if previous.exists():
                previous.rename(site)
            raise
        if previous.exists():
            shutil.rmtree(previous)


def build():
    check_environment()
    revision, refs = read_pin()
    if targets(STAGE) != refs:
        raise ValueError("Node destinations changed. Review scripts/zensical/node-links.json")
    with TemporaryDirectory(prefix="orbidocs-classic-") as tmp:
        work = Path(tmp).resolve()
        source, combined, candidate = work / "locales", work / "combined", work / "candidate"
        source.mkdir()
        files = {ref.partition("#")[0] for ref in refs}
        links, locales = render_locales(ROOT, source, files, revision)
        report = dict(node=revision, locales=locales)
        (source / "localized.json").write_text(json.dumps(report))
        assemble(source, combined)
        discovery = deploy(STAGE, combined / "candidate/site", candidate)
        compact_site(candidate)
        install_aliases(candidate)
        expected = Counter({ref.removeprefix("node:"): n for ref, n in links.items() if ref.startswith("node:")})
        counts = check(None, candidate, report, expected)
        install(candidate, SITE)
        print(json.dumps(dict(node=revision, discovery=discovery, rendered=counts), indent=2))


if __name__ == "__main__":
    build()
