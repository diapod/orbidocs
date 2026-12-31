"""Small S4 projection checks under the Material interpreter."""

import gzip
from pathlib import Path
import tempfile
import unittest
from xml.etree import ElementTree as ET

from check_orca import utterances
from deploy import MAP, ROOT, XHTML, deploy, projection, verify


class Deployment(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        home = Path(tmp.name)
        self.stage, self.site, self.out = home / "stage", home / "site", home / "out"
        for code in ("en", "pl", "cs"):
            path = self.stage / code
            path.mkdir(parents=True)
            (path / "index.md").write_text(code)
            (path / "shared.md").write_text("one source")
            if code != "cs":
                (path / "a č.md").write_text(code)
        css = self.site / "assets/stylesheets/main.test.min.css"
        css.parent.mkdir(parents=True)
        css.write_text(".md-search__input:valid{}" * 2)
        paths, _ = projection(self.stage)
        for file in [self.site / url / "index.html" for url in paths] + [self.site / "404.html"]:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text('<head><link href="/assets/stylesheets/main.test.min.css"></head>'
                            '<main data-md-component="content">'
                            '<input data-md-component="search-query" required></main>')

    def test_map_and_visible_routes_are_distinct(self):
        result = deploy(self.stage, self.site, self.out)
        self.assertEqual((result["pages"], result["locations"], result["alternates"]), (9, 6, 18))
        self.assertEqual((self.out / "robots.txt").read_text(), f"Sitemap: {ROOT}sitemap.xml\n")
        urls = ET.parse(self.out / "sitemap.xml").findall(f"{{{MAP}}}url")
        groups = {node.findtext(f"{{{MAP}}}loc"):
                  {e.get("hreflang"): e.get("href") for e in node.findall(f"{{{XHTML}}}link")}
                  for node in urls}
        self.assertEqual(groups[ROOT + "shared/"], {})
        self.assertEqual(groups[ROOT + "cs/"]["x-default"], ROOT)
        path = "a%20%C4%8D/"
        links = {"en": ROOT + path, "pl": ROOT + "pl/" + path, "x-default": ROOT + path}
        for target in links.values():
            self.assertEqual(groups[target], links)
        self.assertNotIn(ROOT + "cs/" + path, groups)
        self.assertIn(f'href="{ROOT}{path}"', (self.out / "cs/a č/index.html").read_text())
        self.assertNotIn("canonical", (self.out / "404.html").read_text())
        self.assertNotIn("required", (self.out / "404.html").read_text())
        self.assertIn("required", (self.site / "404.html").read_text())
        with self.assertRaises(FileExistsError):
            deploy(self.stage, self.site, self.out)

    def test_reject_stale_archive_bad_alternate_and_missing_page(self):
        deploy(self.stage, self.site, self.out)
        xml = self.out / "sitemap.xml"
        good = xml.read_bytes()
        bad = good.replace(b'hreflang="pl"', b'hreflang="xx"', 1)
        canonical, groups = projection(self.stage)
        xml.write_bytes(bad)
        with self.assertRaisesRegex(ValueError, "compressed"):
            verify(self.out, canonical, groups)
        (self.out / "sitemap.xml.gz").write_bytes(gzip.compress(bad))
        with self.assertRaisesRegex(ValueError, "alternates"):
            verify(self.out, canonical, groups)
        xml.write_bytes(good)
        (self.out / "sitemap.xml.gz").write_bytes(gzip.compress(good))
        (self.out / "pl/shared/index.html").unlink()
        with self.assertRaisesRegex(ValueError, "coverage"):
            verify(self.out, canonical, groups)

    def test_reject_ambiguous_routes_and_unmatched_translations(self):
        (self.stage / "cs/extra.md").touch()
        with self.assertRaisesRegex(ValueError, "unmatched"):
            projection(self.stage)
        (self.stage / "cs/extra.md").unlink()
        (self.stage / "en/README.md").touch()
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            projection(self.stage)


class Reader(unittest.TestCase):
    def test_require_utterances_in_order_even_if_the_dom_trace_contains_labels(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "reader.log"
            log.write_text("SPEECH OUTPUT: 'Polski visited link.'\nSPEECH OUTPUT: 'Szukaj entry.'\n")
            self.assertEqual(utterances(log, ["Polski link", "Szukaj entry"]), 2)
            with self.assertRaisesRegex(ValueError, "missing or out of order"):
                utterances(log, ["Szukaj entry", "Polski link"])
            log.write_text("ACC: 'Szukaj entry.'\n")
            with self.assertRaisesRegex(ValueError, "missing or out of order"):
                utterances(log, ["Szukaj entry"])
            for warning in ("invalid entry", "Szukaj entry required."):
                log.write_text(f"SPEECH OUTPUT: '{warning}'\n")
                with self.assertRaisesRegex(ValueError, "validation"):
                    utterances(log, ["Szukaj entry"])


if __name__ == "__main__":
    unittest.main()
