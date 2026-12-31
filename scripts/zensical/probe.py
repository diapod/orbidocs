"""Opt-in S1 diagnostics. Run with the isolated Zensical interpreter on trusted input."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
import textwrap
import time
from types import SimpleNamespace

from jinja2 import Environment, StrictUndefined

LOCALES = ("en", "pl", "cs")


def prepare(source, project, scope):
    """Build a throwaway projection. Never give Zensical the publication tree."""
    raw = (source / "mkdocs.i18n.generated.yml").read_text()
    if "docs_dir: build/i18n-docs\nsite_dir: output/html-i18n\n" not in raw:
        raise ValueError("Review staging and output paths before running this probe")
    if raw.count("theme:\n  name: material") != 1:
        raise ValueError("Unexpected theme configuration")
    # S1-S3 render local fixtures. Only S4 assigns the publication origin.
    raw = re.sub(r"^site_url: .*\n", "", raw, flags=re.M)
    raw = raw.replace("site_dir: output/html-i18n", "site_dir: site")
    raw = raw.replace("theme:\n  name: material", "theme:\n  variant: classic\n  name: material", 1)
    stage = source / "build/i18n-docs"
    meta = {}
    if scope == "direct":
        shutil.copytree(stage, project / "build/i18n-docs")
        shutil.copytree(source / "overrides", project / "overrides")
        shutil.copy2(source / "main.py", project)
        return raw, meta

    # Render the trusted opt-in lists in their original language directory.
    # This is a measurement fixture, not a replacement for the i18n plugin.
    variables = {}

    def macro(func):
        variables[func.__name__] = func
        return func

    env = SimpleNamespace(project_dir=source, conf={"docs_dir": str(stage)},
                          variables=variables, macro=macro)
    runpy.run_path(str(source / "main.py"))["define_env"](env)
    jinja = Environment(undefined=StrictUndefined, keep_trailing_newline=True)
    docs = project / "docs"
    shutil.copytree(stage / "styles", docs / "styles")
    for lang in LOCALES if scope == "all" else (scope,):
        target = docs if lang == "en" or scope != "all" else docs / lang
        paths = {p.relative_to(stage / loc): p for loc in ("en", lang)
                 for p in (stage / loc).rglob("*") if p.is_file()}
        fallback = rendered = 0
        for rel, src in paths.items():
            dest = target / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            if src.suffix == ".md":
                fallback += not src.is_relative_to(stage / lang)
                text = src.read_text()
                if text.startswith("---\n") and "render_macros: true" in text.split("\n---\n", 1)[0]:
                    file = SimpleNamespace(abs_src_path=str(src), src_path=rel.as_posix())
                    text = jinja.from_string(text).render(page=SimpleNamespace(file=file), **variables)
                    rendered += 1
                    dest.write_text(text)
                    continue
            shutil.copyfile(src, dest)
        meta[lang] = dict(fallback=fallback, rendered=rendered)
    config = raw.split("\nhooks:", 1)[0].replace("build/i18n-docs", "docs")
    shutil.copytree(source / "overrides", project / "overrides")
    if scope == "all":
        # Keep template cost bounded while measuring the combined text fields.
        nav = "nav:\n  - index.md\n  - pl/index.md\n  - cs/index.md\n"
    else:
        config = config.replace("  language: en", f"  language: {scope}")
        language = raw.split(f"        - locale: {scope}\n")[1].split("        - locale: ")[0]
        nav = textwrap.dedent(language[language.index("          nav:\n"):])
    return config + "\n" + nav, meta


def run(project, config):
    (project / "mkdocs.yml").write_text(config)
    start = time.monotonic()
    with (project / "build.log").open("wb") as log:
        proc = subprocess.run([Path(sys.executable).with_name("zensical"), "build", "--clean"],
                              cwd=project, stdout=log, stderr=subprocess.STDOUT,
                              env={**os.environ, "RAYON_NUM_THREADS": "3"})
    seconds = round(time.monotonic() - start, 2)
    log = (project / "build.log").read_text(errors="replace")
    site = project / "site"
    stats = dict(exit=proc.returncode, seconds=seconds, warnings=log.count("Warning:"),
                 macro_errors=log.count("Macro rendering failed in "),
                 html=sum(1 for _ in site.rglob("*.html")))
    if proc.returncode:
        reason = re.search(r"Search field [^\n]+? exceeds the search index limit [^\n]+", log)
        if not reason:
            raise RuntimeError(f"Unexpected build error in {project}: {log[-500:]}")
        stats["rejection"] = reason.group(0)
    else:
        index = (site / "search.json").read_bytes()
        stats.update(items=len(json.loads(index)["items"]), size=len(index),
                     sha256=hashlib.sha256(index).hexdigest())
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("project", type=Path)
    parser.add_argument("scope", choices=("direct", "all", *LOCALES))
    parser.add_argument("separator", choices=("custom", "default", "off"))
    args = parser.parse_args()
    source, project = args.source.resolve(), args.project.resolve()
    if project.is_relative_to(source):
        parser.error("Keep diagnostics outside the source checkout")
    project.mkdir()
    config, meta = prepare(source, project, args.scope)
    if args.scope != "direct":
        raw = (source / "mkdocs.i18n.generated.yml").read_text()
        sep = next(line for line in raw.splitlines() if line.startswith("      separator:"))
        setting = {"custom": ":\n" + sep, "default": "", "off": ":\n      enabled: false"}
        config += "\nplugins:\n  - search" + setting[args.separator] + "\n"
    elif args.separator != "custom":
        parser.error("direct uses the published configuration")
    result = dict(scope=args.scope, separator=args.separator, inputs=meta, **run(project, config))
    encoded = json.dumps(result, indent=2) + "\n"
    (project / "result.json").write_text(encoded)
    print(encoded)


if __name__ == "__main__":
    main()
