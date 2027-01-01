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
    output.mkdir()
    with TemporaryDirectory(prefix="orbidocs-pair-") as tmp:
        trees = Path(tmp) / "sites"
        report = stage(material, classic, trees)
        if digest(contents(published)) != report["rollback"]["original"]:
            raise ValueError("Material differs from the published Pages artifact")
        for target in TARGETS:
            site = trees / target
            subprocess.run([sys.executable, ROOT / "scripts/check_document_privacy.py",
                            "--site", site], check=True)
            path = output / f"{target}.tar"
            with path.open("xb") as stream:
                sizes = measure(site, stream)
            if not check({target: sizes}) or digest(contents(path)) != report[target]["staged"]:
                raise ValueError(f"Archive differs from checked tree or exceeds budget: {target}")
            report[target].update(sizes=sizes, sha256=checksum(path))
    manifest = output / "manifest.json"
    manifest.write_text(json.dumps(dict(schema=SCHEMA, source=source, pages_run=pages_run,
                                        published_sha256=checksum(published), targets=report),
                                   indent=2, sort_keys=True) + "\n")
    return checksum(manifest)


def verify(pair, pin, source, operation):
    if operation not in (*TARGETS, "verify"):
        raise ValueError("Unknown operation")
    path = pair / "manifest.json"
    if checksum(path) != pin:
        raise ValueError("Wrong manifest digest")
    manifest = json.loads(path.read_bytes())
    if (manifest["schema"] != SCHEMA or manifest["source"] != source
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


def select(pair, pin, source, operation, output):
    manifest = verify(pair, pin, source, operation)
    if operation != "verify":
        output.mkdir()
        dest = output / "artifact.tar"
        shutil.copyfile(pair / f"{operation}.tar", dest)
        if checksum(dest) != manifest["targets"][operation]["sha256"]:
            raise ValueError("Staged Pages upload differs from selection")
    return manifest


def check_run(run, repo, number, revision, preparing):
    workflow = "pages" if preparing else "schema-validation"
    events = ("push", "workflow_dispatch") if preparing else ("workflow_dispatch",)
    if (str(run["id"]) != number or run["head_repository"]["full_name"] != repo
            or run["head_branch"] != "public" or (revision and run["head_sha"] != revision)
            or run["path"] != f".github/workflows/orbidocs-{workflow}.yml"
            or run["event"] not in events
            or run["status"] != "completed" or run["conclusion"] != "success"
            or run["run_attempt"] != 1):
        raise ValueError("Require successful first attempt of the expected public workflow and revision")


def download(number, revision, preparing, dest):
    if not re.fullmatch("[1-9][0-9]{0,19}", number):
        raise ValueError("Expected a numeric run ID")
    repo = os.environ["GITHUB_REPOSITORY"]
    run = json.loads(subprocess.check_output(
        ["gh", "api", f"repos/{repo}/actions/runs/{number}"]))
    check_run(run, repo, number, revision, preparing)
    subprocess.run(["gh", "run", "download", number, "-R", repo, "--name",
                    "github-pages" if preparing else PAIR, "--dir", dest], check=True)
    return run["head_sha"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("prepare", "verify", *TARGETS))
    args = parser.parse_args()
    env = os.environ
    if (env["GITHUB_REF"] != "refs/heads/public" or env["GITHUB_EVENT_NAME"] != "workflow_dispatch"
            or env["GITHUB_RUN_ATTEMPT"] != "1"):
        raise ValueError("Fresh manual public dispatch required")
    root = Path(env["RUNNER_TEMP"])
    preparing = args.operation == "prepare"
    number = env["SOURCE_RUN"]
    # A branch advance during the freeze must not strand the tested return.
    revision = None if args.operation == "rollback" else env["GITHUB_SHA"]
    pin = env.get("MANIFEST_SHA256", "")
    if not preparing and not re.fullmatch("[0-9a-f]{64}", pin):
        raise ValueError("Expected the reviewed manifest SHA-256")
    if args.operation in TARGETS and env.get("APPROVED_PAIR") != pin:
        raise ValueError("The repository has not enabled this exact pair")
    with TemporaryDirectory(dir=root) as tmp:
        incoming = Path(tmp)
        revision = download(number, revision, preparing, incoming)
        source = dict(repository=env["GITHUB_REPOSITORY"], revision=revision,
                      run=env["GITHUB_RUN_ID"] if preparing else number)
        if preparing:
            pair = root / PAIR
            pin = prepare(ROOT / "output/html-i18n", ROOT.parent / "classic/output/html-zensical",
                          incoming / "artifact.tar", pair, source, number)
            manifest = verify(pair, pin, source, "verify")
        else:
            manifest = select(incoming, pin, source, args.operation, root / "selected")
        with open(env["GITHUB_STEP_SUMMARY"], "a") as out:
            print(f"### Pages {args.operation}\n\nManifest SHA-256 `{pin}`\n", file=out)
            print("```json", json.dumps(manifest, indent=2), "```", sep="\n", file=out)


if __name__ == "__main__":
    main()
