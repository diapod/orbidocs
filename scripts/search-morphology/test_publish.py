"""Exercise the same hook as the MkDocs multilingual build without network I/O."""

import json
import shutil
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import publish


class PublishTest(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.data = self.root / "data"
        shutil.copytree(publish.DATA, self.data)
        self.enterContext(patch.object(publish, "DATA", self.data))

    def test_bad_table_or_missing_notice_stops_publication(self):
        (self.data / "pl.json").write_bytes(b"[]")
        with self.assertRaisesRegex(ValueError, "checksum"):
            publish.verified_data()
        (self.data / "pl.json").write_bytes((publish.HERE / "data/pl.json").read_bytes())
        (self.data / "cs-NOTICE.md").unlink()
        with self.assertRaises(FileNotFoundError):
            publish.verified_data()

    def test_locale_and_material_version_are_bound_to_the_worker(self):
        site = self.root / "site"
        env = SimpleNamespace(globals={})
        publish.on_env(env, config=SimpleNamespace(site_dir=site), files=[])
        localize = env.globals["localize_search"]
        settings = '{"search":"../../assets/javascripts/workers/search.test.min.js"}'
        self.assertEqual(localize(settings, "en"), settings)
        for locale in publish.NOTICES:
            localized = localize(settings, locale)
            self.assertEqual(localized, localize(settings, locale))
            path = json.loads(localized)["search"]
            self.assertTrue(path.startswith(f"../../assets/javascripts/workers/inflection.{locale}."))
            code = (site / path.removeprefix("../../")).read_text(encoding="utf-8")
            self.assertIn('importScripts("./search.test.min.js")', code)
            self.assertNotEqual(localized, localize(settings.replace("test", "next"), locale))
        for file in self.data.iterdir():
            self.assertEqual((site / "search/inflection" / file.name).read_bytes(), file.read_bytes())

    def test_incompatible_worker_path_rejected(self):
        env = SimpleNamespace(globals={})
        publish.on_env(env, config=SimpleNamespace(site_dir=self.root), files=[])
        with self.assertRaises(ValueError):
            env.globals["localize_search"]('{"search":"unknown.js"}', "pl")
