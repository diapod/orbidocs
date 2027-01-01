"""Measure the published tree and the uncompressed Pages archive before upload."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from transition import stage

WARNING = 900_000_000
LIMIT = 1_000_000_000


def archive_bytes(site, output=None):
    # Match actions/upload-pages-artifact@v4 on Ubuntu and macOS. Count
    # the complete stream, including long names, headers and final padding.
    tar = "gtar" if sys.platform == "darwin" else "tar"
    command = [tar, "--dereference", "--hard-dereference", "--directory", str(site),
               "-cf", "-", "--exclude=.git", "--exclude=.github", "--exclude=.[^/]*", "."]
    # Local TAR_OPTIONS may request compression or change file selection.
    with subprocess.Popen(command, stdout=subprocess.PIPE, env={**os.environ, "TAR_OPTIONS": ""}) as process:
        size = 0
        while chunk := process.stdout.read(1024 * 1024):
            if output is not None:
                output.write(chunk)
            size += len(chunk)
        if process.wait():
            raise subprocess.CalledProcessError(process.returncode, command)
    if not size:
        raise ValueError("Empty Pages archive")
    return size


def measure(site, output=None):
    if site.is_symlink() or not (site / "index.html").is_file():
        raise ValueError(f"Expected a rendered site at {site}")
    files = html = total = 0
    for path in site.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink in Pages tree: {path}")
        if path.is_dir():
            continue
        if not path.is_file():
            raise ValueError(f"Unsupported Pages entry: {path}")
        size = path.stat().st_size
        files += 1
        total += size
        if path.suffix == ".html":
            html += size
    return dict(files=files, html_bytes=html, site_bytes=total, tar_bytes=archive_bytes(site, output))


def report(material, classic=None):
    sizes = dict(material=measure(material))
    if classic is not None:
        sizes["classic"] = measure(classic)
        with TemporaryDirectory(prefix="orbidocs-size-") as tmp:
            pair = Path(tmp) / "transition"
            stage(material, classic, pair)
            sizes["switch"] = measure(pair / "classic")
            sizes["rollback"] = measure(pair / "rollback")
    return sizes


def check(sizes):
    passed = True
    for name, row in sizes.items():
        for key in ("site_bytes", "tar_bytes"):
            size = row[key]
            if size < WARNING:
                continue
            prefix = "::error::" if size >= LIMIT else "::warning::"
            print(f"{prefix}{name} {key} = {size} B, must stay below {LIMIT} B",
                  file=sys.stderr)
            if size >= LIMIT:
                passed = False
    return passed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("material", type=Path)
    parser.add_argument("classic", type=Path, nargs="?")
    args = parser.parse_args()
    sizes = report(args.material, args.classic)
    print(json.dumps(sizes, indent=2))
    sys.exit(0 if check(sizes) else 1)
