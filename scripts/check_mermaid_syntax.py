#!/usr/bin/env python3
"""Check Mermaid source labels and render each diagram in an isolated browser."""

from __future__ import annotations

import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
VERSION = "11.17.2"
SHA256 = "581ed7d74bd9048d0e3a91363927d72ef22942d7722546b27f7cc29e35390eb8"
BUNDLE = ROOT / "build" / f"mermaid-{VERSION}.min.js"
FENCE = re.compile(r"^(`{3,}|~{3,})(.*)$")
HEADER = re.compile(r"(sequenceDiagram|stateDiagram(?:-v2)?)\b")
SEQUENCE_LABEL = re.compile(
    r"(?:actor|participant|alt|else|loop|opt|par|and|critical|option|break|box)\s",
    re.IGNORECASE,
)
ENTITY = re.compile(r"#(?:[0-9]+|[a-zA-Z][a-zA-Z0-9]*);")


def diagrams(path: Path):
    """Yield the first source line and body, skipping other fenced examples."""
    text = path.read_text(encoding="utf-8")
    if path.suffix in {".mmd", ".mermaid"}:
        yield 1, text
        return

    fence = None
    mermaid = False
    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        stripped = line.strip()
        if fence is None:
            match = FENCE.match(stripped)
            if match:
                fence, info = match.groups()
                mermaid = bool(re.match(r"\s*mermaid(?:\s|$)", info))
                start = number + 1
        elif stripped.startswith(fence) and not stripped.strip(fence[0]):
            if mermaid:
                yield start, "\n".join(lines[start - 1:number - 1])
            fence = None
    if fence and mermaid:
        raise ValueError(f"{path}:{start - 1}: unclosed Mermaid fence")


def unsafe_labels(source: str):
    """Mermaid can accept a label suffix as a new statement or state."""
    header = None
    for offset, line in enumerate(source.splitlines()):
        line = line.strip()
        if header is None:
            header = HEADER.match(line)
            continue
        if line.startswith(("%%", "classDef ", "style ")) or ";" not in ENTITY.sub("", line):
            continue
        sequence_label = header[1] == "sequenceDiagram" and SEQUENCE_LABEL.match(line)
        if ":" in line or line.startswith('state "') or sequence_label:
            yield offset


def bundle() -> bytes:
    if BUNDLE.exists():
        data = BUNDLE.read_bytes()
    else:
        with urlopen(f"https://unpkg.com/mermaid@{VERSION}/dist/mermaid.min.js",
                     timeout=45) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError(f"Mermaid {VERSION} SHA-256 mismatch (cache: {BUNDLE})")
    if not BUNDLE.exists():
        BUNDLE.parent.mkdir(parents=True, exist_ok=True)
        BUNDLE.write_bytes(data)
    return data


def render(sources: list[str]) -> list[str | None]:
    candidates = [os.environ["CHROME_BIN"]] if "CHROME_BIN" in os.environ else [
        "google-chrome", "chromium", "chromium-browser",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    chrome = next((name for name in candidates if shutil.which(name)), None)
    if not chrome:
        raise ValueError("Set CHROME_BIN to a Chrome or Chromium executable")

    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        (work / "mermaid.js").write_bytes(bundle())
        shutil.copyfile(ROOT / "scripts/render-mermaid.js", work / "render.js")
        # Pass diagrams as inert JSON, including literal closing script tags.
        data = json.dumps(sources).replace("<", r"\u003c")
        page = work / "check.html"
        page.write_text(f"""<!doctype html>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy"
      content="default-src 'none'; script-src 'self'; style-src 'unsafe-inline'; img-src data:">
<script src="mermaid.js"></script>
<body><script type="application/json" id="sources">{data}</script>
<script src="render.js"></script>""", encoding="utf-8")
        run = subprocess.run([
            chrome, "--headless", "--no-first-run", "--disable-background-networking",
            f"--user-data-dir={work / 'profile'}", "--virtual-time-budget=60000",
            "--dump-dom", page.as_uri(),
        ], capture_output=True, text=True, timeout=120, check=False)
        output = re.search(r"<body>(\[.*\])</body>", run.stdout)
        if run.returncode or not output:
            raise ValueError(f"Chrome did not finish rendering. {run.stderr[-500:]}")
        results = json.loads(html.unescape(output[1]))
        if len(results) != len(sources):
            raise ValueError("Incomplete Mermaid render results")
        return results


def main() -> int:
    blocks = []
    failed = set()
    for path in sorted((ROOT / "doc").rglob("*")):
        if path.suffix not in {".md", ".mmd", ".mermaid"}:
            continue
        for line, source in diagrams(path):
            name = path.relative_to(ROOT)
            for offset in unsafe_labels(source):
                print(f"{name}:{line + offset}: raw semicolon in Mermaid label. "
                      "Use #59; or rephrase the label.", file=sys.stderr)
                failed.add((name, line))
            blocks.append((name, line, source))

    if not blocks:
        raise ValueError("No Mermaid diagrams found")
    results = render([source for _, _, source in blocks])
    for (name, line, _), error in zip(blocks, results):
        if error is not None:
            print(f"{name}:{line}: {error}", file=sys.stderr)
            failed.add((name, line))
    print(f"Mermaid {VERSION}: {len(blocks)} diagrams checked, {len(failed)} failed")
    return int(bool(failed))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        sys.exit(f"Mermaid check failed: {error}")
