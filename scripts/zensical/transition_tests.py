"""Small fixtures for the two directions of the S8 transition."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from transition import EXTRAS, inventory, stage


class Sites(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.material, self.classic, self.output = root / "a", root / "b", root / "out"
        for site in self.material, self.classic:
            (site / "assets/stylesheets").mkdir(parents=True)
            (site / "styles").mkdir()
            (site / "search").mkdir()
            (site / "sitemap.xml").write_text("map")
            (site / "404.html").write_text("missing")
            (site / "search/search_index.json").write_text('{"docs":[]}')
            css = f"assets/stylesheets/main.{site.name}.min.css"
            (site / css).write_text(site.name)
            (site / "index.html").write_text(f'<link href="../{css}">')
        (self.classic / "assets/material-LICENSE.txt").write_text("license")
        with (self.classic / "index.html").open("a") as html:
            for name in sorted(EXTRAS):
                (self.classic / name).write_text(name)
                html.write(f'<script src="/{name}"></script>')

        css = "assets/stylesheets/main.a.min.css"
        self.pins = {css: inventory(self.material)[css]}
        self.enterContext(patch("transition.cached_assets", return_value=self.pins))


class Transition(Sites):
    def prepare(self):
        return stage(self.material, self.classic, self.output)

    def test_exact_fallback_and_forward_assets(self):
        before = inventory(self.material)
        candidate = inventory(self.classic)
        report = self.prepare()
        self.assertEqual(inventory(self.material), before)
        self.assertEqual(inventory(self.classic), candidate)
        self.assertEqual(inventory(self.output / "rollback"), before | candidate_subset(candidate))
        css = "assets/stylesheets/main.a.min.css"
        self.assertEqual(report["classic"]["retained"], {css: before[css]})
        self.assertEqual(inventory(self.output / "classic"), candidate | {css: before[css]})
        with self.assertRaises(FileExistsError):
            self.prepare()

    def test_old_tab_dependency_missing_from_both_sites(self):
        self.pins["assets/retired.js"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "cached asset"):
            self.prepare()

    def test_changed_versioned_asset_under_existing_url(self):
        (self.material / "assets/stylesheets/main.a.min.css").write_text("different")
        with self.assertRaisesRegex(ValueError, "cached asset"):
            self.prepare()

    def test_cache_collision(self):
        (self.classic / "search/search_index.json").write_text("stale")
        with self.assertRaisesRegex(ValueError, "Cache collision"):
            self.prepare()

    def test_missing_license(self):
        (self.classic / "assets/material-LICENSE.txt").unlink()
        with self.assertRaisesRegex(ValueError, "Missing Material license"):
            self.prepare()

    def test_lazy_worker_must_survive(self):
        workers = self.material / "assets/javascripts/workers"
        workers.mkdir(parents=True)
        (workers / "old.js").write_text("worker")
        with self.assertRaisesRegex(ValueError, "changed asset set"):
            self.prepare()

    def test_new_dependency_requires_review(self):
        (self.classic / "styles/other.js").write_text("other")
        (self.classic / "404.html").write_text('<script src="styles/other.js"></script>')
        with self.assertRaisesRegex(ValueError, "changed asset set"):
            self.prepare()

    def test_reject_incomplete_and_nested_outputs(self):
        with self.assertRaisesRegex(ValueError, "scratch"):
            stage(self.material, self.classic, self.material / "preview")
        (self.classic / "styles/s3.js").unlink()
        with self.assertRaisesRegex(ValueError, "Missing local"):
            self.prepare()

    def test_reject_links_in_input(self):
        (self.classic / "link").symlink_to(self.material)
        with self.assertRaisesRegex(ValueError, "symlink"):
            self.prepare()


def candidate_subset(files):
    return {name: files[name] for name in EXTRAS | {"assets/stylesheets/main.b.min.css",
                                                    "assets/material-LICENSE.txt"}}
