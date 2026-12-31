"""Shared lexical operations for offline builds and S0/S1 scoring."""

import hashlib
import html
import re
import subprocess
from collections import defaultdict


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def vocabulary(docs, lang):
    words = set()
    for doc in docs:
        if doc["location"].startswith(lang + "/"):
            text = doc["title"] + " " + doc["text"]
            plain = html.unescape(re.sub(r"<[^>]+>", " ", text)).lower()
            words.update(re.findall(r"[^\W\d_]{3,}", plain))
    return words


def families(keys, vocab):
    # Direct overlap only. An ambiguous form must not merge two entire families.
    groups = defaultdict(list)
    for word in sorted(vocab):
        for key in keys.get(word, ()):
            groups[key].append(word)
    return dict(groups)


def hunspell_keys(dictionary, words):
    result = subprocess.run(
        ["hunspell", "-s", "-p", "/dev/null", "-i", "UTF-8", "-d", str(dictionary)],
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
