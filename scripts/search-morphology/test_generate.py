"""Network-free checks of the offline dictionary pipeline."""

import gzip
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from generate import (LOCK, SGJP, UD, build, czech_keys, fetch, group_bytes,
                      polish, polish_keys, sources, ud_keys)
from lexicon import digest, vocabulary
from measure import checked_bundle, read_groups


def token(form, lemma, pos="NOUN", index="1"):
    return f"{index}\t{form}\t{lemma}\t{pos}\t_\t_\t0\troot\t_\t_\n"


class AnalysisTest(unittest.TestCase):
    def test_only_words_observed_in_one_locale(self):
        docs = [{"location": "pl/a", "title": "Węzły", "text": "<br>ŁĄCZA &amp; a 42"},
                {"location": "cs/a", "title": "uzel", "text": ""}]
        self.assertEqual(vocabulary(docs, "pl"), {"węzły", "łącza"})

    def test_polish_ambiguity_support_counts_forms_once(self):
        lines = ["prawa\tprawo\tsubst", "prawa\tprawy\tadj", "prawe\tprawy\tadj",
                 "prawa\tPrawa\tsubst", "prawa\tprawa\tsubst"] * 2 + ["praw\tprawo\tsubst"]
        words = {"prawa", "prawe", "praw"}
        self.assertEqual(polish_keys(lines, words)["prawa"], {("noun", "prawo")})
        self.assertEqual(polish_keys(lines, words), polish_keys(reversed(lines), words))

    def test_nominalizations_participles_and_negation_stay_apart(self):
        lines = ["pisać\tpisać\tinf", "pisze\tpisać\tfin:sg",
                 "pisanie\tpisać\tger:sg:aff", "pisania\tpisać\tger:pl:aff",
                 "niepisanie\tpisać\tger:sg:neg", "pisany\tpisać\tppas:sg:aff"]
        words = {line.split("\t")[0] for line in lines}
        groups = group_bytes(polish_keys(lines, words), words)
        self.assertEqual(json.loads(groups), [["pisania", "pisanie"], ["pisać", "pisze"]])

    def test_ud_skips_ranges_empty_nodes_and_proper_names(self):
        lines = [token("HLASY", "hlas"), token("hlas", "jiný"), token("hlasy", "město"),
                 token("jiná", "jiný", index="1-2"), token("jiné", "jiný", index="2.1"),
                 token("jméno", "jméno", "PROPN")]
        words = {"hlas", "hlasy", "jiná", "jiné", "jméno"}
        self.assertEqual(ud_keys(lines, words), {"hlas": {"hlas"}, "hlasy": {"město"}})
        self.assertEqual(ud_keys(lines, words), ud_keys(reversed(lines), words))
        with self.assertRaises(ValueError):
            ud_keys(["1\tbad"], words)

    def test_czech_priorities_and_conflicting_curated_forms(self):
        ud = {"práva": {"právě"}, "uzlu": {"uzel"}}
        fallback = {"uzlu": {"jiný"}, "sítě": {"síť"}}
        lexemes = {"one": {"lemma": "právo", "forms": ["práva", "právem"]}}
        words = {"práva", "uzlu", "sítě"}
        self.assertEqual(czech_keys(words, ud, fallback, lexemes),
                         {"práva": {"právo"}, "uzlu": {"uzel"}, "sítě": {"síť"}})
        lexemes["two"] = {"lemma": "jiný", "forms": ["práva"]}
        with self.assertRaises(ValueError):
            czech_keys(words, ud, fallback, lexemes)

    def test_unique_direct_groups_and_manifest_reader(self):
        keys = {"aaa": {1, 2}, "bbb": {1, 2, 3}, "ccc": {3}, "ddd": {4}}
        data = group_bytes(keys, set(keys))
        self.assertEqual(data, b'[["aaa","bbb"],["bbb","ccc"]]')
        self.assertEqual(len(read_groups(data, set(keys))), 2)
        for bad in (b'[]', b'[["aaa"]]', b'[["bbb","aaa"]]', b'[["aaa","eee"]]',
                    b'[["aaa","bbb"],["aaa","bbb"]]'):
            with self.assertRaises(ValueError):
                read_groups(bad, set(keys))


class BundleTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.index = self.root / "site/search/search_index.json"
        self.index.parent.mkdir(parents=True)
        self.index.write_bytes(json.dumps({"docs": [
            {"location": "pl/a", "title": "głos", "text": "głosy"},
            {"location": "cs/a", "title": "hlas", "text": "hlasy"},
        ]}).encode())
        self.out = self.root / "bundle"

    def test_site_and_existing_output_are_protected(self):
        with self.assertRaises(ValueError):
            build(self.index, self.root, self.root / "site/tables")
        with self.assertRaises(FileExistsError):
            build(self.index, self.root, self.root)

    def test_wrong_licenses_and_cached_bytes_stop_before_use(self):
        lock = sources(LOCK.read_bytes())
        (self.root / SGJP).write_bytes(b"partial")
        with patch("generate.subprocess.run") as run:
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                fetch(self.root, {SGJP: lock["files"][SGJP]})
            run.assert_not_called()
        lock["files"][SGJP]["license"] = "CC0-1.0"
        with self.assertRaises(ValueError):
            sources(json.dumps(lock))

    def test_failed_download_is_never_cached(self):
        def corrupt(args, **kwargs):
            Path(args[args.index("--output") + 1]).write_bytes(b"partial")

        with patch("generate.subprocess.run", side_effect=corrupt):
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                fetch(self.root, {SGJP: sources(LOCK.read_bytes())["files"][SGJP]})
        self.assertFalse((self.root / SGJP).exists())

    def test_missing_copyright_is_fatal(self):
        f = self.root / SGJP
        f.write_bytes(gzip.compress(b"#!DICT-ID test\n#<COPYRIGHT>\nMissing end\n"))
        with self.assertRaisesRegex(ValueError, "Unterminated"):
            polish(f, set())

    def test_offline_build_checks_both_locales_and_notices(self):
        lock = sources(LOCK.read_bytes())
        for name, entry in lock["files"].items():
            file = self.root / name
            if name == SGJP:
                header = "#!DICT-ID test\n#<COPYRIGHT>\nTest terms\n#</COPYRIGHT>\n"
                file.write_bytes(gzip.compress((header + "głos\tgłos\tsubst\ngłosy\tgłos\tsubst\n").encode()))
            else:
                file.write_text(token("hlasy", "hlas") if name in UD else "test", encoding="utf-8")
            entry["sha256"] = digest(file)
        test_lock = self.root / LOCK.name
        test_lock.write_text(json.dumps(lock), encoding="utf-8")
        with (patch("generate.LOCK", test_lock), patch("measure.LOCK", test_lock),
              patch("measure.PIN", digest(self.index)),
              patch("generate.subprocess.check_output", return_value="(Hunspell 1.7.3)"),
              patch("generate.hunspell_keys", return_value={"hlas": {"hlas"}})):
            build(self.index, self.root, self.out)
            checked_bundle(self.out)
            self.assertIn("Test terms", (self.out / "pl-NOTICE.txt").read_text(encoding="utf-8"))
            (self.out / "pl-NOTICE.txt").write_bytes(b"")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                checked_bundle(self.out)
            (self.root / UD[-1]).write_bytes(b"drift")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                build(self.index, self.root, self.root / "failed")
            self.assertFalse((self.root / "failed").exists())


if __name__ == "__main__":
    unittest.main()
