"""Prepare and select exact Pages archives. Never extract or execute site content."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory

from pages_size import LIMIT, check, measure
from transition import digest, stage

TARGETS = ("classic", "rollback")
SCHEMA = "orbidocs.pages-pair.v1"
PUBLIC_PAIR = "orbidocs.pages-pair.v2"
PAIR = "orbidocs-pages-pair"
ROOT = Path(__file__).resolve().parents[2]


def checksum(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a regular file: {path.name}")
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def contents(path):
    """Read the Pages TAR as data. Apply S9 to the actual bytes and payload."""
    if not 0 < path.stat().st_size < LIMIT:
        raise ValueError("Invalid archive length")
    files = {}
    total = 0
    with tarfile.open(path, "r:") as archive:
        for member in archive:
            if member.isdir() and member.name == ".":
                continue
            name = member.name.removeprefix("./")
            if (not member.name.startswith("./") or "\\" in name
                    or any(not part or part.startswith(".") for part in name.split("/"))):
                raise ValueError("Unexpected Pages path")
            if member.isdir():
                continue
            total += member.size
            if (not member.isfile() or member.issparse() or member.size < 0
                    or name in files or total >= LIMIT):
                raise ValueError("Invalid Pages archive member or size")
            with archive.extractfile(member) as stream:
                files[name] = hashlib.file_digest(stream, "sha256").hexdigest()
    if "index.html" not in files:
        raise ValueError("Missing Pages root")
    return files


def prepare(material, classic, published, output, source, pages_run):
    baseline = dict(schema=SCHEMA, pages_run=pages_run, published_sha256=checksum(published))
    return build_pair(material, classic, output, source, baseline, digest(contents(published)))


def build_pair(material, classic, output, source, provenance, published_inventory=None):
    output.mkdir()
    with TemporaryDirectory(prefix="orbidocs-pair-") as tmp:
        trees = Path(tmp) / "sites"
        report = stage(material, classic, trees)
        if published_inventory is not None and published_inventory != report["rollback"]["original"]:
            raise ValueError("Material differs from the published Pages artifact")
        for target in TARGETS:
            site = trees / target
            subprocess.run([sys.executable, ROOT / "scripts/check_document_privacy.py",
                            "--site", site], check=True)
            path = output / f"{target}.tar"
            with path.open("xb") as stream:
                sizes = measure(site, stream)
            files = contents(path)
            if not check({target: sizes}) or digest(files) != report[target]["staged"]:
                raise ValueError(f"Archive differs from checked tree or exceeds budget: {target}")
            report[target].update(sizes=sizes, sha256=checksum(path))
    manifest = output / "manifest.json"
    manifest.write_text(json.dumps(dict(**provenance, source=source, targets=report),
                                   indent=2, sort_keys=True) + "\n")
    return checksum(manifest)


def verify(pair, pin, source, operation, schema=SCHEMA):
    if operation not in (*TARGETS, "verify"):
        raise ValueError("Unknown operation")
    path = pair / "manifest.json"
    if checksum(path) != pin:
        raise ValueError("Wrong manifest digest")
    manifest = json.loads(path.read_bytes())
    if (manifest["schema"] != schema or manifest["source"] != source
            or set(manifest["targets"]) != set(TARGETS)):
        raise ValueError("Wrong release identity")
    # Require a usable return before switching. A damaged candidate must
    # never prevent recovery of a good rollback from the pinned pair.
    for target in (("rollback",) if operation == "rollback" else TARGETS):
        row = manifest["targets"][target]
        archive = pair / f"{target}.tar"
        if checksum(archive) != row["sha256"] or archive.stat().st_size != row["sizes"]["tar_bytes"]:
            raise ValueError(f"Wrong TAR bytes: {target}")
        files = contents(archive)
        if digest(files) != row["staged"]:
            raise ValueError(f"Wrong staged files: {target}")
        for name, value in row["retained"].items():
            if files.pop(name, None) != value:
                raise ValueError(f"Wrong compatibility asset: {target}")
        if len(files) != row["files"] or digest(files) != row["original"]:
            raise ValueError(f"Wrong original site: {target}")
    return manifest


def select(pair, pin, source, operation, output, schema=SCHEMA):
    manifest = verify(pair, pin, source, operation, schema)
    if operation != "verify":
        output.mkdir()
        dest = output / "artifact.tar"
        shutil.copyfile(pair / f"{operation}.tar", dest)
        if checksum(dest) != manifest["targets"][operation]["sha256"]:
            raise ValueError("Staged Pages upload differs from selection")
    return manifest


def check_run(run, repo, number, revision, preparing):
    pages = run["path"] == ".github/workflows/orbidocs-pages.yml"
    legacy = run["path"] == ".github/workflows/orbidocs-schema-validation.yml"
    if (str(run["id"]) != number or run["head_repository"]["full_name"] != repo
            or run["head_branch"] != "public" or (revision and run["head_sha"] != revision)
            or not (pages or (legacy and not preparing))
            or run["event"] not in (("push", "workflow_dispatch") if pages else ("workflow_dispatch",))
            or run["status"] != "completed" or run["conclusion"] != "success"
            or run["run_attempt"] != 1):
        raise ValueError("Require successful first attempt of the expected public workflow and revision")
    return PUBLIC_PAIR if pages else SCHEMA


def download(number, revision, preparing, dest):
    if not re.fullmatch("[1-9][0-9]{0,19}", number):
        raise ValueError("Expected a numeric run ID")
    repo = os.environ["GITHUB_REPOSITORY"]
    run = json.loads(subprocess.check_output(
        ["gh", "api", f"repos/{repo}/actions/runs/{number}"]))
    schema = check_run(run, repo, number, revision, preparing)
    subprocess.run(["gh", "run", "download", number, "-R", repo, "--name",
                    "github-pages" if preparing else PAIR, "--dir", dest], check=True)
    return run["head_sha"], schema


def package(root, source, mode):
    """Prepare a fresh pair from the two validated checkouts on this runner."""
    pair = root / PAIR
    pin = build_pair(ROOT / "output/html-i18n", ROOT.parent / "classic/output/html-zensical",
                     pair, source, dict(schema=PUBLIC_PAIR))
    operation = "classic" if mode == "publish" else "verify"
    manifest = select(pair, pin, source, operation, root / "selected", PUBLIC_PAIR)
    return pin, manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("package", "prepare", "verify", *TARGETS))
    args = parser.parse_args()
    env = os.environ
    if env["GITHUB_REF"] != "refs/heads/public" or env["GITHUB_RUN_ATTEMPT"] != "1":
        raise ValueError("Fresh public run required")
    root = Path(env["RUNNER_TEMP"])
    if args.operation == "package":
        mode = env["PAGES_MODE"]
        event = env["GITHUB_EVENT_NAME"]
        if ((event, mode) not in {("push", "publish"), ("workflow_dispatch", "publish"),
                                  ("workflow_dispatch", "verify")}
                or (mode == "publish" and env["APPROVED_PAIR"])):
            raise ValueError("Unexpected or frozen Pages publication")
        source = dict(repository=env["GITHUB_REPOSITORY"], revision=env["GITHUB_SHA"],
                      run=env["GITHUB_RUN_ID"])
        pin, manifest = package(root, source, mode)
    else:
        if env["GITHUB_EVENT_NAME"] != "workflow_dispatch":
            raise ValueError("Manual public dispatch required")
        pin, manifest = transition(root, env, args.operation)
    with open(env["GITHUB_STEP_SUMMARY"], "a") as out:
        print(f"### Pages {args.operation}\n\nManifest SHA-256 `{pin}`\n", file=out)
        print("```json", json.dumps(manifest, indent=2), "```", sep="\n", file=out)


def transition(root, env, operation):
    preparing = operation == "prepare"
    number = env["SOURCE_RUN"]
    # A branch advance during the freeze must not strand the tested return.
    revision = None if operation == "rollback" else env["GITHUB_SHA"]
    pin = env.get("MANIFEST_SHA256", "")
    if not preparing and not re.fullmatch("[0-9a-f]{64}", pin):
        raise ValueError("Expected the reviewed manifest SHA-256")
    if operation in TARGETS and env.get("APPROVED_PAIR") != pin:
        raise ValueError("The repository has not enabled this exact pair")
    with TemporaryDirectory(dir=root) as tmp:
        incoming = Path(tmp)
        revision, schema = download(number, revision, preparing, incoming)
        source = dict(repository=env["GITHUB_REPOSITORY"], revision=revision,
                      run=env["GITHUB_RUN_ID"] if preparing else number)
        if preparing:
            pair = root / PAIR
            pin = prepare(ROOT / "output/html-i18n", ROOT.parent / "classic/output/html-zensical",
                          incoming / "artifact.tar", pair, source, number)
            manifest = verify(pair, pin, source, "verify")
        else:
            manifest = select(incoming, pin, source, operation, root / "selected", schema)
        return pin, manifest


if __name__ == "__main__":
    main()
