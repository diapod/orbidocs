"""Choose the CI renderer set from the complete Git change, independent of path filters."""

import json
import os
from pathlib import Path
import re
import subprocess


def mechanism(path):
    if path.startswith(("scripts/zensical/", "scripts/search-morphology/")):
        # Reports and runbooks are prose. Dictionary notices ship with the worker.
        return path.startswith("scripts/search-morphology/data/") or not path.endswith(".md")
    return (path.startswith(("styles/", "overrides/", ".github/workflows/orbidocs-",
                             "scripts/build-", "scripts/generate-"))
            or path in {"Makefile", "requirements-docs.txt", "main.py",
                        "mkdocs.yml", "mkdocs.i18n.yml", ".nav.yml",
                        "scripts/capability_registry_docs.py", "scripts/check-capability-registry.py",
                        "scripts/check-constitution.py", "scripts/site_discovery.py"})


def changed(base):
    if not re.fullmatch("[0-9a-f]{40}", base):
        raise ValueError("Expected the full base revision")
    if base == "0" * 40:
        args = ["ls-tree", "-r", "--name-only", "-z", "HEAD"]
    else:
        # Keep both ends of a rename. A missing base must never select Classic alone.
        args = ["diff", "--no-renames", "--name-only", "-z", base, "HEAD", "--"]
    return (os.fsdecode(p) for p in subprocess.check_output(["git", *args]).split(b"\0") if p)


def compare(event, payload, ref):
    if event == "workflow_dispatch":
        return True
    if event == "pull_request":
        # The checkout is the event's merge result, including conflict resolutions.
        bases = [payload["pull_request"]["base"]["sha"]]
    elif event == "push":
        bases = [payload["before"]]
        if ref == "refs/heads/public":
            # A skipped or failed public push may already contain the renderer change.
            repo = os.environ["GITHUB_REPOSITORY"]
            url = f"repos/{repo}/actions/workflows/orbidocs-pages.yml/runs?branch=public&status=success&per_page=1"
            runs = json.loads(subprocess.check_output(["gh", "api", url]))["workflow_runs"]
            bases.append(runs[0]["head_sha"] if runs else "0" * 40)
    else:
        raise ValueError("Unsupported validation event")
    return any(mechanism(path) for base in dict.fromkeys(bases) for path in changed(base))


if __name__ == "__main__":
    payload = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_bytes())
    both = compare(os.environ["GITHUB_EVENT_NAME"], payload, os.environ["GITHUB_REF"])
    print("Classic and Material" if both else "Classic only")
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        print("compare=" + str(both).lower(), file=out)
