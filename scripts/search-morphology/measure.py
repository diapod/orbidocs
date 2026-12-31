"""Reproduce the offline comparison of generated tables with the S1 reference."""

import argparse
import gzip
import json
from importlib.metadata import version
from pathlib import Path

from compare import (HERE, LANGS, PIN, WORKER, analyze, checked_index, evaluate,
                     expand, pairs, rank, rows, static_lookup)
from generate import (LOCK, czech_inputs, czech_keys, group_bytes, sources,
                      verify, verify_files)
from lexicon import digest, families, vocabulary

SUPPLEMENT = "4e2b5fcc360c751d61ddd02ecca4c80e12cd36be0787ddab465a774afc53c61c"
MODES = ("original", "simplemma", "generated")


def checked_bundle(folder):
    manifest = json.loads((folder / "manifest.json").read_bytes())
    files = {"pl.json", "cs.json", "pl-NOTICE.txt", "cs-NOTICE.md", LOCK.name}
    if (manifest["format"] != "orbidocs.inflection-groups.v1"
            or manifest["index_sha256"] != PIN
            or manifest["licenses"] != {"pl.json": "BSD-2-Clause", "cs.json": "CC-BY-SA-4.0"}
            or set(manifest["sha256"]) != files):
        raise ValueError("Unexpected dictionary manifest")
    for name in files:
        verify(folder / name, manifest["sha256"][name])
    verify(folder / LOCK.name, digest(LOCK))
    verify(folder / "cs-NOTICE.md", digest(HERE / "cs-NOTICE.md"))
    return manifest


def read_groups(payload, words):
    groups = json.loads(payload)
    if not isinstance(groups, list) or not groups or groups != sorted(groups):
        raise ValueError("Expected sorted groups")
    if len(set(map(tuple, groups))) != len(groups):
        raise ValueError("Repeated group")
    for forms in groups:
        if len(forms) < 2 or forms != sorted(set(forms)) or not words.issuperset(forms):
            raise ValueError("Expected distinct vocabulary forms")
    return dict(enumerate(groups))


def czech_stages(inputs, words, expected):
    data = sources(LOCK.read_bytes())
    verify_files(inputs, data)
    ud, fallback = czech_inputs(inputs, words)
    if group_bytes(czech_keys(words, ud, fallback, data["lexemes"]), words) != expected:
        raise ValueError("Rebuilt Czech groups differ from the bundle")
    return {
        "ud": read_groups(group_bytes(ud, words), words),
        "ud_cc0": read_groups(group_bytes(czech_keys(words, ud, fallback, {}), words), words),
    }


def prepare(lang, docs, plans, folder, inputs):
    words = vocabulary(docs, lang)
    pos, neg = pairs(lang, words)
    payload = (folder / f"{lang}.json").read_bytes()
    groups = read_groups(payload, words)
    reference = families(analyze("simplemma", lang, words, None), words)
    tables = {"generated": groups, "simplemma": {k: g for k, g in reference.items() if len(g) > 1}}
    if lang == "cs":
        tables.update(czech_stages(inputs, words, payload))
    stats = {
        "positive_pairs": len(pos), "negative_pairs": len(neg),
        "groups": len(groups), "forms": len(static_lookup(groups)),
        "json_bytes": len(payload), "gzip_bytes": len(gzip.compress(payload, 9, mtime=0)),
        "original": evaluate(pos, neg, {}),
    }
    for mode, table in tables.items():
        lookup = static_lookup(table)
        metrics = evaluate(pos, neg, lookup)
        if mode not in MODES:
            metrics.pop("missed")
        stats[mode] = metrics
        for plan in plans:
            if plan["locale"] == lang:
                plan["queries"][mode] = expand(plan["query"], lookup, table)
    return stats


def scores(cases):
    summary = {"count": len(cases)}
    for mode in cases[0]["rank"]:
        ranks = [r["rank"][mode] for r in cases]
        summary[mode] = {"first": ranks.count(1), "top5": sum(0 < (r or 0) <= 5 for r in ranks)}
    return summary


def measure(site, folder, inputs):
    index = checked_index(site)
    manifest = checked_bundle(folder)
    verify(HERE / "supplement.tsv", SUPPLEMENT)
    if version("simplemma") != "2.0.0":
        raise ValueError("Expected Simplemma 2.0.0")
    previous = json.loads((HERE / "results.json").read_bytes())
    plans = rows("queries.tsv") + rows("supplement.tsv")
    for row in plans:
        row["queries"] = {"original": row["query"]}
    docs = json.loads(index.read_bytes())["docs"]
    result = {"manifest": manifest, "worker_sha256": WORKER, "supplement_sha256": SUPPLEMENT}
    for lang in LANGS:
        result[lang] = prepare(lang, docs, plans, folder, inputs)
    ranked = rank(site, plans)
    if ranked["controls"] != previous["controls"]:
        raise ValueError("S1 control result changed")
    for row, ranks in zip(plans, ranked["runs"], strict=True):
        del row["queries"]
        row["rank"] = ranks
    original = [row for row in plans if "section" in row]
    for row, old in zip(original, previous["cases"], strict=True):
        if any(row[k] != old[k] for k in ("locale", "section", "query")) or any(
                row["rank"][k] != old["rank"][k] for k in ("original", "simplemma")):
            raise ValueError(f"S1 reference changed for {row['query']}")
    for lang in LANGS:
        cases = [row for row in plans if row["locale"] == lang]
        for label, field in (("s0", "section"), ("supplement", "location")):
            result[lang][label] = scores([row for row in cases if field in row])
    result["ranks"] = {}
    for lang in LANGS:
        cases = [row for row in plans if row["locale"] == lang]
        result["ranks"][lang] = {row["query"]: row["rank"] for row in cases}
        if len(result["ranks"][lang]) != len(cases):
            raise ValueError(f"Duplicate {lang} query")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("sources", type=Path)
    args = parser.parse_args()
    print(json.dumps(measure(args.site, args.bundle, args.sources), indent=2, ensure_ascii=False, sort_keys=True))
