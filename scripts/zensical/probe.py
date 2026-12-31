"""Opt-in S1 diagnostics. Run with the isolated Zensical interpreter on trusted input."""

import argparse
import json
from pathlib import Path

from classic import LOCALES, prepare, run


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
