"""Small offline checks for the independent Classic build."""

from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from build import check_environment, install
from node_links import read_pin, review, targets
from serve import server


class ClassicBuild(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        home = Path(tmp.name)
        self.stage, self.site, self.new = home / "stage", home / "html-zensical", home / "new"
        self.stage.mkdir()
        (self.new / "styles").mkdir(parents=True)
        (self.new / "styles/s3.js").write_text("new")

    def test_check_pins_before_rendering(self):
        check_environment()
        with patch("build.version", return_value="unknown"), self.assertRaisesRegex(ValueError, "zensical-env"):
            check_environment()

    def test_inventory_preserves_fragments_and_requires_known_paths(self):
        (self.stage / "x.md").write_text("[a](node:a.md#one) [b](orbidocs:b.md)")
        (self.stage / "y.md").write_text("[a](node:a.md#two) [c](node:a.md#one)")
        refs = targets(self.stage)
        self.assertEqual(refs, ["a.md#one", "a.md#two"])
        rev = "1" * 40
        manifest = self.stage / "pin.json"
        with patch("node_links.subprocess.check_output", return_value="a.md\n"):
            manifest.write_text(review(self.stage, rev, refs))
            self.assertEqual(read_pin(manifest), (rev, refs))
            with self.assertRaises(ValueError):
                review(self.stage, rev, ["absent.md"])
        with self.assertRaises(ValueError):
            review(self.stage, "HEAD", refs)

    def test_replace_only_known_output_and_drop_stale_files(self):
        self.site.mkdir()
        previous = self.site / "old"
        previous.touch()
        with self.assertRaises(ValueError):
            install(self.new, self.site)
        self.assertTrue(previous.exists())
        (self.site / "styles").mkdir()
        (self.site / "styles/s3.js").write_text("old")
        install(self.new, self.site)
        self.assertFalse(previous.exists())
        self.assertEqual((self.site / "styles/s3.js").read_text(), "new")

    def test_failed_install_keeps_previous_site(self):
        install(self.new, self.site)
        self.new.mkdir()
        rename = Path.rename

        def fail_final_move(path, destination):
            if path.name == "ready":
                raise OSError("interrupted install")
            return rename(path, destination)

        with patch.object(Path, "rename", fail_final_move), self.assertRaises(OSError):
            install(self.new, self.site)
        self.assertEqual((self.site / "styles/s3.js").read_text(), "new")

    def test_interrupted_install_requires_review(self):
        previous = self.site.with_name("." + self.site.name + ".previous")
        previous.mkdir()
        with self.assertRaisesRegex(ValueError, "interrupted"):
            install(self.new, self.site)
        self.assertTrue(previous.exists())

    def test_incomplete_output_is_not_served(self):
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            server(self.new, 0)


if __name__ == "__main__":
    unittest.main()
