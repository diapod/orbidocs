"""Check only Orca's generated utterances from dedicated S4 or S6 keyboard runs."""

import argparse
import json
from pathlib import Path
import re

LABELS = {
    "en": ("Skip to content", "Navigation", "Search", "DIA / Orbiplex Core Values",
           "Human Dignity and Justice"),
    "pl": ("Przejdź do treści", "Nawigacja", "Szukaj", "Wartości podstawowe DIA / Orbiplex",
           "Człowiek, godność i sprawiedliwość"),
    "cs": ("Přeskočit obsah", "Navigace", "Hledat", "Základní hodnoty DIA / Orbiplex",
           "Člověk, důstojnost a spravedlnost"),
}


def utterances(path, expected):
    lines = re.findall(r"SPEECH OUTPUT: '([^']+)'", path.read_text())
    if any("invalid entry" in s or "entry required" in s for s in lines):
        raise ValueError(f"{path.name}: unexpected form validation")
    spoken = iter(" ".join(s.split()).replace(" visited link", " link").rstrip(".") for s in lines)
    for phrase in expected:
        if phrase not in spoken:
            raise ValueError(f"{path.name}: missing or out of order: {phrase}")
    return len(expected)


def check(folder, interactive=False):
    result = {}
    for browser in ("firefox", "chromium"):
        for code, (skip, menu, query, title, first) in LABELS.items():
            name = f"{browser}-{code}"
            links = {"en": "English", "pl": "Polski", "cs": "Česky"}
            if interactive:
                marker = {"en": "current language", "pl": "bieżący język", "cs": "aktuální jazyk"}
                links[code] += f" ({marker[code]})"
            result[name] = {
                "tab": utterances(folder / f"{name}-tab.log", [
                    skip + " link", menu + " collapsed button",
                    *(label + " link" for label in links.values()), query + " entry"]),
                "skip": utterances(folder / f"{name}-skip.log", [
                    skip + " link", "main content", title + " heading 1", first + " heading 2"])
            }
            if interactive:
                result[name]["results"] = utterances(folder / f"{name}-results.log", [
                    query + " entry", "List with 10 items", "Orbiplex Swarm Vision link"])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--interactive", action="store_true", help="Require S6 language and result names")
    args = parser.parse_args()
    print(json.dumps(check(args.folder, args.interactive), indent=2))
