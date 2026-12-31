"""Small checks for the migration measurements. No site or network required."""

import tempfile
from pathlib import Path
import unittest

from baseline import inventory, summary
from compare_routes import compare
from limits import field_limit, positions, sizes


class Diagnostics(unittest.TestCase):
    def test_limit_is_inclusive_and_changes_after_powers_of_two(self):
        for count, limit in ((28899, 32768), (32768, 32768), (32769, 16384),
                             (65536, 16384), (65537, 8192), (86674, 8192)):
            with self.subTest(count=count):
                self.assertEqual(field_limit(count), limit)
        with self.assertRaises(ValueError):
            field_limit(2**30 + 1)

    def test_custom_bound_is_utf8_and_path_adds_parts(self):
        item = {"location": "p/", "title": "abab", "text": "żół", "path": ["a", "żół"]}
        self.assertEqual(list(sizes([item], 4)), [
            dict(location="p/", field="text", bytes=6, positions=1),
            dict(location="p/", field="path", bytes=7, positions=2),
        ])

    def test_default_counts_markup_blocks_and_js_separators(self):
        self.assertEqual(positions("<p>a<b>b</b>c</p>"), 3)
        self.assertEqual(positions("nym/dh did:obx P104-013 v1.2\ufeffa.b"), 9)
        self.assertEqual(positions(" \t ! \n"), 0)
        self.assertEqual(positions("a<b"), 2)

    def test_urls_ids_duplicates_and_case(self):
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            (site / "pl").mkdir()
            (site / "index.html").write_text('<h1 id="x"></h1><a name="x"></a>')
            (site / "pl/index.html").write_text('<div id="ż"></div>')
            (site / "404.html").write_text("")
            pages = inventory(site)
            self.assertEqual(pages, {"/": ["x"], "/pl/": ["ż"], "/404.html": []})
            self.assertEqual(summary(pages)["anchors"], 2)
            diff = compare({"/": ["x", "__nav_1"], "/z/": []}, pages, [
                {"location": "pl/#%C5%BC"}, {"location": "pl/#Ż"}, {"location": "z/"},
            ])
            self.assertEqual(diff["missing"], ["/z/"])
            self.assertEqual(diff["missing_ids"], 1)
            self.assertEqual(diff["missing_outside_nav"], [])
            self.assertEqual(diff["lost_targets"], ["pl/#Ż", "z/"])


if __name__ == "__main__":
    unittest.main()
