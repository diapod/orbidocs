"""Audit field limits on real Zensical 0.1.8 indexes. See README for the pinned source."""

from collections import Counter
import json
from pathlib import Path
import re
import sys

DEFAULT = r'[\s\-_,:!=\[\]()\\"`/]+|\.(?!\d)'
# JS \s includes BOM but excludes the extra control characters in Python \s.
SPACE = r"\t-\r \xa0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff"
BREAKS = re.compile(DEFAULT.replace(r"\s", SPACE).replace(r"\d", "[0-9]"))


def field_limit(count):
    if not 0 <= count <= 2**30:
        raise ValueError(f"Unrepresentable item count: {count}")
    return 1 << (30 - max(1, (count - 1).bit_length()))


def positions(text):
    """Count runs in the default tokenizer's text blocks, including incomplete markup."""
    start = count = 0
    for delimiter in re.finditer("[<>]", text):
        if delimiter[0] == ">":
            start = delimiter.end()
        else:
            count += sum(bool(word) for word in BREAKS.split(text[start:delimiter.start()]))
            start = delimiter.start()
    return count + sum(bool(word) for word in BREAKS.split(text[start:]))


def sizes(items, minimum):
    for item in items:
        for field in ("title", "text", "path"):
            parts = item[field] if field == "path" else [item[field]]
            length = sum(len(part.encode()) for part in parts)
            if length > minimum:
                yield dict(location=item["location"], field=field, bytes=length,
                           positions=sum(positions(part) for part in parts))


def audit(files):
    counts, records = {}, {}
    for lang, file in files.items():
        data = json.loads(file.read_bytes())
        if data["config"] != {"lang": [lang], "separator": DEFAULT}:
            raise ValueError(f"Unexpected search configuration in {lang}")
        counts[lang] = len(data["items"])
        records[lang] = data["items"]
    counts["all"] = sum(counts.values())
    minimum = field_limit(counts["all"])
    long_fields = {lang: list(sizes(items, minimum)) for lang, items in records.items()}
    for lang, count in counts.items():
        limit = field_limit(count)
        fields = long_fields[lang] if lang != "all" else sum(long_fields.values(), [])
        print(lang, count, limit)
        for key in ("bytes", "positions"):
            excess = [f for f in fields if f[key] > limit]
            print(key, dict(Counter(f["field"] for f in excess)),
                  "max among byte candidates", max((f[key] for f in fields), default=None))
    return long_fields


if __name__ == "__main__":
    root = Path(sys.argv[1])
    fields = audit({lang: root / f"{lang}-standard/site/search.json" for lang in ("en", "pl", "cs")})
    with (root / "long-fields.json").open("x") as out:
        json.dump(fields, out, indent=2)
        out.write("\n")
