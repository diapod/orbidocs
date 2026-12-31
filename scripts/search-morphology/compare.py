"""Offline evaluation only. Never write into a published site."""

import argparse
import csv
import gzip
import hashlib
import html
import json
import re
import subprocess
import tempfile
from collections import defaultdict
from importlib.metadata import distribution
from itertools import permutations, product
from pathlib import Path

import simplemma
import snowballstemmer

HERE = Path(__file__).resolve().parent
LANGS = {"pl": ("pl_PL", "polish"), "cs": ("cs_CZ", "czech")}
ENGINES = ("hunspell", "simplemma", "snowball")
PIN = "671a3ac1e7055e76c6549c21c97d6f86a214ad493031c82611052f20c7868dbc"
WORKER = "cfb35333fafd6d2eb148eba21452849fb7fbde32fdfbf986836573f963106188"
FIXTURES = {
    "families.tsv": "d4292ee990d629167819fd9b360468a84462959b4e21b2f3d1a877a78925848e",
    "queries.tsv": "5ee247ac5ad6d4f24cd5d63d974f1b2b2f4a58ace9e2077e60e0ac62909b7749",
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(name):
    with (HERE / name).open(encoding="utf-8") as file:
        return list(csv.DictReader(file, delimiter="\t"))


def vocabulary(docs, lang):
    words = set()
    for doc in docs:
        if doc["location"].startswith(lang + "/"):
            text = doc["title"] + " " + doc["text"]
            plain = html.unescape(re.sub(r"<[^>]+>", " ", text)).lower()
            words.update(re.findall(r"[^\W\d_]{3,}", plain))
    return words


def analyze(engine, lang, words, folder):
    dictionary, language = LANGS[lang]
    if engine == "hunspell":
        result = subprocess.run(
            ["hunspell", "-s", "-p", "/dev/null", "-i", "UTF-8", "-d", str(folder / dictionary)],
            input="\n".join(sorted(words)) + "\n", capture_output=True, check=True, encoding="utf-8",
        )
        if result.stderr:
            raise ValueError(result.stderr)
        output = defaultdict(set)
        for line in result.stdout.splitlines():
            parts = line.split()
            if len(parts) == 2 and parts[0] in words:
                output[parts[0]].add(parts[1])
        return output
    if engine == "simplemma":
        return {word: {simplemma.lemmatize(word, lang=lang, greedy=False)} for word in sorted(words)}
    stemmer = snowballstemmer.stemmer(language)
    return {word: {stemmer.stemWord(word)} for word in sorted(words)}


def input_bytes(engine, lang, folder):
    dictionary, language = LANGS[lang]
    if engine == "hunspell":
        return sum((folder / f"{dictionary}.{suffix}").stat().st_size for suffix in ("aff", "dic"))
    if engine == "simplemma":
        data = f"simplemma/strategies/dictionaries/data/{lang}.plzma"
        return distribution("simplemma").locate_file(data).stat().st_size
    return distribution("snowballstemmer").locate_file(
        f"snowballstemmer/{language}_stemmer.py"
    ).stat().st_size


def families(keys, vocab):
    # Direct overlap only. An ambiguous form must not merge two entire families.
    groups = defaultdict(list)
    for word in sorted(vocab):
        for key in keys.get(word, ()):
            groups[key].append(word)
    return dict(groups)


def alternatives(keys, groups, word):
    return {form for key in keys.get(word, ()) for form in groups.get(key, ())} - {word}


def pairs(lang, vocab):
    positive, negative = set(), set()
    for row in rows("families.tsv"):
        if row["locale"] != lang:
            continue
        forms, contrasts = row["forms"].split(), row["contrasts"].split()
        missing = set(forms + contrasts) - vocab
        if missing:
            raise ValueError(f"{lang} corpus missing {missing}")
        positive.update(permutations(forms, 2))
        negative.update(product(forms, contrasts))
        negative.update(product(contrasts, forms))
    if positive & negative:
        raise ValueError("Contradictory lexical labels")
    return positive, negative


def evaluate(positive, negative, keys):
    def linked(a, b):
        return bool(keys.get(a, set()) & keys.get(b, set()))

    def prefix(a, b):
        return b.startswith(a)

    def matches(a, b):
        return prefix(a, b) or linked(a, b)

    result = {
        "linked_positive": sum(linked(*p) for p in positive),
        "linked_negative": sum(linked(*p) for p in negative),
        "positive": sum(matches(*p) for p in positive),
        "negative": sum(matches(*p) for p in negative),
        "new_false": sorted(a + ">" + b for a, b in negative if linked(a, b) and not prefix(a, b)),
    }
    if keys:
        result["missed"] = sorted(a + ">" + b for a, b in positive if not matches(a, b))
    return result


def expand(query, keys, groups):
    # The unmodified query retains Material prefix matching. Added forms
    # use a unit boost so Material does not append another wildcard.
    terms = query.split()
    if not all(word.isalpha() and word.islower() for word in terms):
        return query
    added = {v for w in terms for v in alternatives(keys, groups, w)
             if not v.startswith(tuple(terms))}
    return " ".join(terms + [v + "^1" for v in sorted(added)])


def static_lookup(groups):
    # Reconstruct the client lookup from the serialized vocabulary only.
    index_keys = defaultdict(set)
    for key, forms in groups.items():
        for form in forms:
            index_keys[form].add(key)
    return index_keys


def compare(lang, folder, docs, plans):
    vocab = vocabulary(docs, lang)
    pos, neg = pairs(lang, vocab)
    queries = [row for row in plans if row["locale"] == lang]
    terms = {word for row in queries for word in row["query"].split()}
    report = {
        "vocabulary": len(vocab), "positive_pairs": len(pos), "negative_pairs": len(neg),
        "absent_query_terms": sorted(terms - vocab), "original": evaluate(pos, neg, {}),
    }
    for engine in ENGINES:
        keys = analyze(engine, lang, vocab | terms, folder)
        all_groups = families(keys, vocab)
        groups = {key: words for key, words in all_groups.items() if len(words) > 1}
        index_keys = static_lookup(groups)
        payload = json.dumps(groups, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
        report[engine] = {
            **evaluate(pos, neg, index_keys),
            "input_bytes": input_bytes(engine, lang, folder),
            "groups": len(groups), "json_bytes": len(payload),
            "gzip_bytes": len(gzip.compress(payload, compresslevel=9, mtime=0)),
        }
        for row in queries:
            row["queries"][engine] = expand(row["query"], index_keys, groups)
            row["queries"][engine + "_analyzed"] = expand(row["query"], keys, all_groups)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("dictionaries", type=Path)
    args = parser.parse_args()
    for name, expected in FIXTURES.items():
        if digest(HERE / name) != expected:
            raise ValueError(f"S0 fixture changed: {name}")
    (worker,) = (args.site / "assets/javascripts/workers").glob("search.*.js")
    if digest(worker) != WORKER:
        raise ValueError("Material worker changed")
    folder = args.dictionaries.resolve()
    for line in (HERE / "dictionaries.sha256").read_text().splitlines():
        expected, name = line.split()
        if digest(folder / name) != expected:
            raise ValueError(f"Dictionary drift in {name}")
    index = args.site / "search/search_index.json"
    if digest(index) != PIN:
        raise ValueError("Rebuild the pinned S0 index before comparing results")
    plans = rows("queries.tsv")
    for row in plans:
        row["queries"] = {"original": row["query"]}
    docs = json.loads(index.read_bytes())["docs"]
    result = {lang: compare(lang, folder, docs, plans) for lang in LANGS}
    with tempfile.TemporaryDirectory() as work:
        path = Path(work) / "plans.json"
        path.write_text(json.dumps(plans), encoding="utf-8")
        run = subprocess.run(
            ["node", "--max-old-space-size=4096", HERE / "rank.mjs", args.site, path],
            check=True, stdout=subprocess.PIPE, encoding="utf-8",
        )
    ranked = json.loads(run.stdout)
    result["controls"] = ranked["controls"]
    result["index_sha256"] = PIN
    result["worker_sha256"] = WORKER
    for row, ranks in zip(plans, ranked["runs"], strict=True):
        del row["queries"]
        row["rank"] = ranks
    for lang in LANGS:
        cases = [row for row in plans if row["locale"] == lang]
        for mode in ("original", *ENGINES):
            result[lang][mode]["hits_at_5"] = sum(
                0 < (row["rank"][mode] or 0) <= 5 for row in cases
            )
            if mode != "original":
                result[lang][mode]["analyzed_hits_at_5"] = sum(
                    0 < (row["rank"][mode + "_analyzed"] or 0) <= 5 for row in cases
                )
    result["cases"] = plans
    print(json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
