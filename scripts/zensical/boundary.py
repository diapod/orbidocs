"""Cross the 32,768-item boundary by adding only short sections to the EN fixture."""

import json
from pathlib import Path
import shutil
import sys

from classic import run


def check(root, target):
    base = root / "en-standard"
    count = len(json.loads((base / "site/search.json").read_bytes())["items"])
    if count >= target:
        raise ValueError(f"{count} items already reach {target}")
    project = root / f"boundary-{target}"
    project.mkdir()
    for folder in ("docs", "overrides"):
        shutil.copytree(base / folder, project / folder)
    for begin in range(count, target, 128):
        sections = ["# " + str(begin) + "\n\nx\n"]
        sections.extend(f"## {i}\n\nx\n" for i in range(begin + 1, min(begin + 128, target)))
        (project / "docs" / f"padding-{begin}.md").write_text("\n".join(sections))
    result = run(project, (base / "mkdocs.yml").read_text())
    print(result, flush=True)
    if target == 32768:
        if result.get("items") != target:
            raise RuntimeError("The padded build did not reach exactly 32768 items")
    elif "maximum 16384 for 32769 items" not in result.get("rejection", ""):
        raise RuntimeError("The first item above 32768 did not trigger the expected limit")


if __name__ == "__main__":
    for total in (32768, 32769):
        check(Path(sys.argv[1]), total)
