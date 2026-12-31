"""S3. Render three strict Classic sites from one multilingual staging tree."""

import argparse
from collections import Counter
import json
import os
from pathlib import Path
import re
import subprocess

from classic import LOCALES, prepare, run

# Match only the inline destinations used by this corpus. Check the inventory
# against the unmodified render so a code sample cannot be silently rewritten.
CROSS = re.compile(r"(?<=\]\()\s*((?:node|orbidocs):[\w./#-]+)(?=\))")
HREF = re.compile(r'href="((?:node|orbidocs):[^"]+)"')
WRAPPED = re.compile(r"(?<=\]\()\n    (?=\.\./60-solutions/023-artifact-delivery/"
                     r"023-artifact-delivery\.md#mailbox-)")
BLOB = "https://github.com/diapod/node/blob/"


def classify(fixture):
    log = re.sub(r"\x1b\[[0-9;]*m", "", (fixture / "build.log").read_text())
    warnings = Counter()
    for path, line, col in re.findall(r"╭─\[ (.*?):(\d+):(\d+) \]", log):
        text = (fixture / "docs" / path).read_text().splitlines()
        n = int(line) - 1
        target = text[n][int(col) - 1:]
        if target.startswith(("node:", "orbidocs:")):
            kind = target.partition(":")[0]
        elif not target and WRAPPED.search("\n".join(text[n:n+2])):
            kind = "multiline"
        else:
            raise ValueError(f"Unclassified warning in {path} line {line}")
        warnings[kind] += 1
    if sum(warnings.values()) != log.count("Warning:") or not warnings:
        raise ValueError("Review diagnostic format or rebaseline on the new corpus")
    return warnings


def destination(value, page, docs, files, revision):
    scheme, _, ref = value.partition(":")
    path, fragment, anchor = ref.partition("#")
    if not path or path.startswith("/") or ".." in path.split("/"):
        raise ValueError(value)
    if scheme == "node" and path in files:
        return BLOB + revision + "/" + ref
    if scheme == "orbidocs" and (docs / path).is_file():
        return os.path.relpath(docs / path, page.parent) + fragment + anchor
    raise ValueError(f"Unknown repository target {value}")


def render(source, output, lang, files, revision):
    project = output / lang
    project.mkdir()
    config, metadata = prepare(source, project, lang)
    config = config.replace("site_name: Orbiplex Documentation", "site_name: Orbiplex")
    # Classic provides active flags. Its page and nav objects compare unequal
    # even on the current route, which loses the highlight and mobile TOC.
    template = project / "overrides/partials/nav-item.html"
    text = template.read_text()
    for old, new in (("nav_item == page", "nav_item.active"), ("index == page", "index.active")):
        if text.count(old) != 1:
            raise ValueError(f"Review the navigation override for {old}")
        text = text.replace(old, new)
    template.write_text(text)
    docs = project / "docs"
    stage = source / "build/i18n-docs"
    fallback = [p.relative_to(docs).as_posix() for p in docs.rglob("*.md")
                if not (stage / lang / p.relative_to(docs)).exists()]
    (project / "fallback.json").write_text(json.dumps(sorted(fallback)) + "\n")
    targets = Counter()
    wrapped = 0
    for page in docs.rglob("*.md"):
        original = page.read_text()
        targets.update(CROSS.findall(original))
        text = CROSS.sub(lambda m: destination(m[1], page, docs, files, revision), original)
        if page.name.startswith("104-post-quantum-"):
            text, count = WRAPPED.subn("", text)
            wrapped += count
        if original != text:
            page.write_text(text)
    result = run(project, config + "\nplugins:\n  - search:\n      enabled: false\n")
    print(lang, result, flush=True)
    if any(result[key] for key in ("exit", "warnings", "macro_errors", "items")):
        log = (project / "build.log").read_text(errors="replace")
        raise ValueError(f"Failed {lang} render: {log[:2000]}")
    return targets, dict(**metadata[lang], **result, multiline=wrapped,
                         links=dict(Counter(v.partition(":")[0] for v in targets.elements())))


def render_locales(source, output, files, revision):
    results = {}
    actual = Counter()
    for lang in LOCALES:
        links, results[lang] = render(source, output, lang, files, revision)
        actual.update(links)
    return actual, results


def build(source, fixture, node, revision, output):
    if any(output.is_relative_to(p) for p in (source, fixture, node, Path(__file__).resolve().parents[2])):
        raise ValueError("Use fresh scratch space outside the inputs")
    if not re.fullmatch("[a-f0-9]{40}", revision):
        raise ValueError("Pin a full Node commit")
    files = set(subprocess.check_output(
        ["git", "-C", node, "ls-tree", "-r", "--name-only", revision], text=True).splitlines())
    output.mkdir()
    warnings = classify(fixture)
    expected = Counter()
    for html in (fixture / "site").rglob("*.html"):
        expected.update(HREF.findall(html.read_text()))
    actual, results = render_locales(source, output, files, revision)
    if actual != expected or sum(r["multiline"] for r in results.values()) != warnings["multiline"]:
        raise ValueError("Staged links do not match the initial rendered inventory")
    report = dict(node=revision, warnings=warnings, locales=results)
    (output / "localized.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("source", "fixture", "node", "output"):
        parser.add_argument(name, type=Path)
    parser.add_argument("revision")
    args = parser.parse_args()
    build(args.source.resolve(), args.fixture.resolve(), args.node.resolve(),
          args.revision, args.output.resolve())
