"""Small checks of the offline scorer, independent of the installed website."""

import unittest

from compare import evaluate, expand, families, static_lookup


class ComparisonTest(unittest.TestCase):
    def test_ambiguity_is_one_hop(self):
        groups = families(
            {"nazwa": {"noun"}, "nazwę": {"noun", "verb"}, "nazwać": {"verb"}},
            {"nazwa", "nazwę", "nazwać"},
        )
        self.assertEqual(expand("nazwa", static_lookup(groups), groups), "nazwa nazwę^1")

    def test_existing_prefix_counts_once(self):
        keys = {"sieć": {"a"}, "sieci": {"a"}, "sieciowy": {"a"}}
        counts = evaluate({("sieci", "sieć")}, {("sieci", "sieciowy")}, keys)
        self.assertEqual((counts["positive"], counts["negative"], counts["new_false"]), (1, 1, []))
        self.assertEqual(expand("sieci", keys, families(keys, keys)), "sieci sieć^1")

    def test_query_cannot_enlarge_static_vocabulary(self):
        keys = {"uzlu": {"a"}, "uzel": {"a"}, "uzly": {"a"}}
        groups = families(keys, {"uzel", "uzly"})
        self.assertEqual(expand("uzlu", static_lookup(groups), groups), "uzlu")
        self.assertEqual(expand("uzlu", keys, groups), "uzlu uzel^1 uzly^1")

    def test_passthrough(self):
        for query in ('"Tania inteligencja"', '"Levná inteligence"', "P104-013", "nym/dh",
                      "did:obx", "pseudonym-vault.v1", "X25519MLKEM768"):
            keys = {word: {"collision"} for word in query.split()}
            self.assertEqual(expand(query, keys, {"collision": ["unused"]}), query)


if __name__ == "__main__":
    unittest.main()
