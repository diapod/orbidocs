"""Build independent PL and CS inflection tables outside the published site."""

import argparse
import gzip
import hashlib
import json
import subprocess
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

from lexicon import digest, families, hunspell_keys, vocabulary

HERE = Path(__file__).resolve().parent
LOCK = HERE / "sources.json"
SGJP = "sgjp-20261213.tab.gz"
UD = tuple(f"cs_{code}-ud-{split}.conllu"
           for code in ("cac", "cltt") for split in ("train", "dev", "test"))
LICENSES = {
    SGJP: "BSD-2-Clause",
    "cs_CZ.dic": "CC0-1.0",
    "cs_CZ.aff": "CC0-1.0",
    **dict.fromkeys(UD, "CC-BY-SA-4.0"),
}


def sources(raw):
    data = json.loads(raw)
    if data["lexemes_license"] != "CC0-1.0":
        raise ValueError("Unexpected lexeme license")
    if {k: v["license"] for k, v in data["files"].items()} != LICENSES:
        raise ValueError("Unexpected dictionary set or license")
    return data


def verify(file, expected):
    if digest(file) != expected:
        raise ValueError(f"SHA-256 mismatch for {file.name}")


def verify_files(folder, data):
    for name, spec in data["files"].items():
        verify(folder / name, spec["sha256"])


def fetch(folder, files):
    folder.mkdir(parents=True, exist_ok=True)
    for name, spec in files.items():
        dest = folder / name
        if dest.exists():
            verify(dest, spec["sha256"])
            continue
        with tempfile.TemporaryDirectory(dir=folder) as temp:
            path = Path(temp) / name
            subprocess.run(
                ["curl", "-q", "--proto", "=https", "-fsSL", "--retry", "2",
                 "--max-time", "300", "--output", path, spec["url"]], check=True,
            )
            verify(path, spec["sha256"])
            path.rename(dest)


def polish_class(tag):
    pos = tag.split(":", 1)[0]
    if pos in {"subst", "depr"}:
        return "noun"
    if pos in {"adj", "adja", "adjp"}:
        return "adj"
    if pos in {"inf", "fin", "praet", "impt", "imps", "bedzie", "winien", "aglt", "pcon", "pant"}:
        return "verb"
    if pos in {"ger", "ppas", "pact"}:
        # Keep nominalizations, participles and their polarity separate.
        return pos + ":" + tag.rsplit(":", 1)[-1]
    return pos


def polish_keys(lines, words):
    candidates = defaultdict(set)
    for line in lines:
        form, lemma, tag, *_ = line.rstrip("\n").split("\t")
        if form in words and lemma[0].islower():
            candidates[form].add((polish_class(tag), lemma))

    # Count distinct forms in this locale before resolving any ambiguity.
    support = Counter(key for keys in candidates.values() for key in keys)
    for form, keys in candidates.items():
        nouns = {key for key in keys if key[0] == "noun" or key[0].startswith("ger:")}
        pool = nouns or keys
        best = max(support[k] for k in pool)
        candidates[form] = {k for k in pool if support[k] == best}
    return candidates


def polish(file, words):
    with gzip.open(file, "rt", encoding="utf-8") as lines:
        identifier = next(lines).strip()
        if not identifier.startswith("#!DICT-ID ") or next(lines).strip() != "#<COPYRIGHT>":
            raise ValueError("SGJP header missing")
        notice = []
        for line in lines:
            if line.strip() == "#</COPYRIGHT>":
                break
            notice.append(line)
        else:
            raise ValueError("Unterminated SGJP notice")
        if not notice:
            raise ValueError("Empty SGJP notice")
        return polish_keys(lines, words), identifier + "\n\n" + "".join(notice)


def ud_keys(lines, words):
    counts = defaultdict(Counter)
    for line in lines:
        if line.startswith("#") or not line.strip():
            continue
        row = line.rstrip("\n").split("\t")
        if len(row) != 10:
            raise ValueError("Malformed CoNLL-U row")
        if not row[0].isdigit():  # Skip empty nodes and multiword ranges.
            continue
        form, lemma, pos = row[1].lower(), row[2], row[3]
        if pos not in {"VERB", "NOUN", "ADJ", "ADV", "AUX"}:
            continue
        if not lemma.isalpha() or not lemma.islower():
            continue
        if form in words:
            counts[form][lemma] += 1
        if lemma in words:
            counts[lemma][lemma] += 1
    return {f: {max(c, key=lambda k: (c[k], k == f, k))} for f, c in counts.items()}


def conllu(folder):
    for name in UD:
        with (folder / name).open(encoding="utf-8") as lines:
            yield from lines


def czech_keys(words, ud, fallback, lexemes):
    result = {word: ud.get(word, fallback.get(word, set())) for word in words}
    selected = {}
    for entry in lexemes.values():
        lemma = entry["lemma"]
        for form in words.intersection(entry["forms"]):
            if selected.setdefault(form, lemma) != lemma:
                raise ValueError("Ambiguous curated lexeme")
            result[form] = {lemma}
    return result


def czech_inputs(folder, words):
    ud = ud_keys(conllu(folder), words)
    fallback = hunspell_keys(folder.resolve() / "cs_CZ", words)
    if not ud or not fallback:
        raise ValueError("Empty Czech input analysis")
    return ud, fallback


def group_bytes(keys, words):
    groups = sorted({tuple(g) for g in families(keys, words).values() if len(g) > 1})
    if not groups:
        raise ValueError("No multi-form groups for this locale")
    return json.dumps(groups, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def build(index, folder, output):
    if output.exists() or output.is_symlink():
        raise FileExistsError(output)
    index = index.resolve()
    if index.parent.name == "search" and output.resolve().is_relative_to(index.parents[1]):
        raise ValueError("Choose a destination outside the site")
    lock = LOCK.read_bytes()
    data = sources(lock)
    verify_files(folder, data)
    version = subprocess.check_output(["hunspell", "-v"], text=True).splitlines()[0]
    if "Hunspell 1.7.3)" not in version:
        raise ValueError(f"Expected Hunspell 1.7.3, got {version}")

    raw = index.read_bytes()
    docs = json.loads(raw)["docs"]
    index_sha256 = hashlib.sha256(raw).hexdigest()
    del raw
    pl, cs = (vocabulary(docs, lang) for lang in ("pl", "cs"))
    if not pl or not cs:
        raise ValueError("Expected both pl/ and cs/ documents")
    keys, notice = polish(folder / SGJP, pl)
    ud, fallback = czech_inputs(folder, cs)
    czech = czech_keys(cs, ud, fallback, data["lexemes"])

    # Publish both dictionaries, their notices and provenance as one new directory.
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        bundle = Path(temp) / "bundle"
        bundle.mkdir()
        (bundle / "pl.json").write_bytes(group_bytes(keys, pl))
        (bundle / "cs.json").write_bytes(group_bytes(czech, cs))
        (bundle / "pl-NOTICE.txt").write_text(
            "Polish inflection groups derived from the SGJP form list (BSD-2-Clause).\n"
            + data["files"][SGJP]["url"] + "\n" + notice, encoding="utf-8",
        )
        (bundle / "cs-NOTICE.md").write_bytes((HERE / "cs-NOTICE.md").read_bytes())
        (bundle / LOCK.name).write_bytes(lock)
        manifest = {
            "format": "orbidocs.inflection-groups.v1",
            "index_sha256": index_sha256,
            "licenses": {"pl.json": "BSD-2-Clause", "cs.json": "CC-BY-SA-4.0"},
            "sha256": {file.name: digest(file) for file in bundle.iterdir()},
        }
        (bundle / "manifest.json").write_text(
            json.dumps(manifest, sort_keys=True, indent=2) + "\n", encoding="utf-8",
        )
        bundle.rename(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("fetch").add_argument("sources", type=Path)
    offline = commands.add_parser("build")
    offline.add_argument("index", type=Path)
    offline.add_argument("sources", type=Path)
    offline.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.action == "fetch":
        fetch(args.sources, sources(LOCK.read_bytes())["files"])
    else:
        build(args.index, args.sources, args.output)


if __name__ == "__main__":
    main()
