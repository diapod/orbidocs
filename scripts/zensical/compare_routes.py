"""Check the S0 routes and addressable search sections against a combined S1 build."""

import json
from pathlib import Path
import sys
from urllib.parse import unquote

from baseline import inventory, summary


def compare(reference, candidate, documents):
    def missing(location):
        page, _, fragment = location.partition("#")
        url = "/" + unquote(page).lstrip("/")
        return url not in candidate or (fragment and unquote(fragment) not in candidate[url])

    removed = {url: sorted(set(ids) - set(candidate.get(url, [])))
               for url, ids in reference.items()}
    return {
        "missing": sorted(reference.keys() - candidate.keys()),
        "added": sorted(candidate.keys() - reference.keys()),
        "missing_ids": sum(map(len, removed.values())),
        "missing_outside_nav": [url + "#" + anchor for url, ids in removed.items()
                                for anchor in ids if not anchor.startswith("__nav_")],
        "lost_targets": sorted({d["location"] for d in documents if missing(d["location"])}),
    }


if __name__ == "__main__":
    root = Path(sys.argv[1])
    material = root / "base/output/html-i18n/search/search_index.json"
    documents = json.loads(material.read_bytes())["docs"]
    reference = json.loads((root / "s0/inventory.json").read_bytes())
    candidate = inventory(root / "all-off/site")
    print(summary(candidate))
    diff = compare(reference, candidate, documents)
    with (root / "differences.json").open("x") as out:
        json.dump(diff, out, indent=2)
    print({k: len(v) if isinstance(v, list) else v for k, v in diff.items()})
