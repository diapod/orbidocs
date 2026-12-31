"""Review the Node destinations used by Orbidocs without copying a second Git tree."""

import argparse
import json
from pathlib import Path
import re
import subprocess

from localized import CROSS

MANIFEST = Path(__file__).with_name("node-links.json")


def targets(stage):
    return sorted({ref.removeprefix("node:") for page in stage.rglob("*.md")
                   for ref in CROSS.findall(page.read_text()) if ref.startswith("node:")})


def read_pin(manifest=MANIFEST):
    data = json.loads(manifest.read_text())
    refs = data["targets"]
    if (set(data) != {"revision", "targets"} or not re.fullmatch("[0-9a-f]{40}", data["revision"])
            or not refs or sorted(set(refs)) != refs):
        raise ValueError("Invalid Node link inventory")
    return data["revision"], refs


def review(node, revision, refs):
    if not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError("Provide the full Node commit")
    tree = subprocess.check_output(
        ["git", "-C", node, "ls-tree", "-r", "--name-only", revision], text=True)
    missing = {ref.partition("#")[0] for ref in refs} - set(tree.splitlines())
    if not refs or missing:
        raise ValueError(f"Check Node destinations at {revision}: {sorted(missing)}")
    return json.dumps(dict(revision=revision, targets=refs), indent=2) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("node", type=Path)
    parser.add_argument("--update", metavar="COMMIT")
    args = parser.parse_args()
    revision = args.update or read_pin()[0]
    content = review(args.node, revision, targets(Path("build/i18n-docs")))
    if args.update:
        MANIFEST.write_text(content)
    elif MANIFEST.read_text() != content:
        raise SystemExit("Review the Node link inventory and update it explicitly")
    print("Checked Node file paths at", revision)
