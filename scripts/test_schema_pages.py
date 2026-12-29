"""Schema pages must have a one-to-one mapping to canonical sources."""

import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).with_name("generate-schema-docs.py")
SPEC = importlib.util.spec_from_file_location("schema_docs", SCRIPT)
generator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(generator)


class SchemaPagesTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.pages = Path(tmp.name)
        directory = patch.object(generator, "GENERATED_SCHEMAS_DIR", self.pages)
        directory.start()
        self.addCleanup(directory.stop)
        self.source = Path("_shared/example.v1.schema.json")
        self.page = self.pages / "example.v1.md"

    def test_nested_schema_owns_flat_page(self):
        self.page.touch()
        self.assertEqual(generator.page_errors([self.source], check_missing=True), [])

    def test_missing_page_allows_generation_but_fails_check(self):
        self.assertEqual(generator.page_errors([self.source], check_missing=False), [])
        errors = generator.page_errors([self.source], check_missing=True)
        self.assertIn("Missing schema page", errors[0])

    def test_orphan_is_reported_without_deleting_it(self):
        self.page.write_text("stale", encoding="utf-8")
        for check in (False, True):
            errors = generator.page_errors([], check_missing=check)
            self.assertIn("Orphan schema page", errors[0])
            self.assertIn(self.page.name, errors[0])
        self.assertEqual(self.page.read_text(encoding="utf-8"), "stale")

    def test_duplicate_basename_cannot_overwrite_a_page(self):
        errors = generator.page_errors([self.source, Path(self.source.name)], check_missing=False)
        self.assertIn("Conflicting owners", errors[0])
