"""Offline regression fixtures for the multilingual site and its link gate."""

import importlib.util
import tempfile
import unittest
from pathlib import Path

from check_published_links import check_site

SCRIPT = Path(__file__).with_name("build-i18n-docs.py")
SPEC = importlib.util.spec_from_file_location("build_i18n", SCRIPT)
i18n = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(i18n)


class StagingTest(unittest.TestCase):
    def test_rebase_both_ends_and_preserve_fragment(self):
        for lang in i18n.LOCALES:
            page = i18n.SOURCE_DOC_DIR / f"normative/20-vision/{lang}/VISION.{lang}.md"
            self.assertEqual(
                i18n.rewrite_markdown_links(
                    '[p](../../../project/p.md#pact) [v](../../values/en/v.en.md?q=a#x "v")',
                    page,
                ),
                '[p](../../project/p.md#pact) [v](../values/v.md?q=a#x "v")',
            )

    def test_shared_source_and_external_paths(self):
        page = i18n.SOURCE_DOC_DIR / "project/p.md"
        other = "[external](https://example.org/pl/p.pl.md) [node](node:doc/p.pl.md) `p.pl.md`"
        self.assertEqual(
            i18n.rewrite_markdown_links("[v](../values/en/v.en.md#x) " + other, page),
            "[v](../values/v.md#x) " + other,
        )


class PublishedLinksTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.site = Path(tmp.name)

    def write(self, name, content):
        path = self.site / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_duplicate_fragments_on_classic(self):
        self.write("index.html", '<span id="same"></span><span id="same"></span>')
        self.assertEqual(check_site(self.site), [])
        self.assertIn("ambiguous fragment #same", check_site(self.site, unique_fragments=True)[0])

    def test_empty_site_fails(self):
        self.assertIn("index.html", check_site(self.site)[0])

    def test_relative_absolute_and_local_links(self):
        self.write("index.html", '<a href="cs/#odkaz">cs</a>')
        self.write("cs/index.html", """
            <a name="odkaz"></a><a href="#odkaz">here</a>
            <a href="../pl/tekst/?lang=pl#%C5%BCaba">PL</a>
            <a href="/pl/tekst#shared">alias</a>
            <a href="/data/a%20b.json">fixture</a>
            <a href="https://example.org/missing">outside</a>
            <a href="//example.org/no">outside</a>
            <a href="mailto:test@example.org">mail</a>
            <script>const text = '<a href="missing">';</script>""")
        self.write("pl/tekst/index.html", '<div id="shared"></div><h2 id="żaba">Żaba</h2>')
        self.write("data/a b.json", "{}")
        self.assertEqual(check_site(self.site), [])

    def test_missing_page_index_and_localized_anchor(self):
        self.write("index.html", """<a href="pl/vision.md">missing page</a>
<a href="invalid/">directory only</a>
<a href="pl/#english">wrong anchor</a>""")
        self.write("invalid/example.json", "{}")
        self.write("pl/index.html", '<h2 id="polski">Tytuł</h2>')
        errors = check_site(self.site)
        self.assertEqual(len(errors), 3)
        self.assertIn("pl/vision.md", errors[0])
        self.assertIn("invalid/", errors[1])
        self.assertIn("index.html:3:", errors[2])
        self.assertIn("missing #english in pl/index.html", errors[2])


class HistoricalLinksTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.site = Path(tmp.name)
        (self.site / "index.html").write_text('<h1 id="now">Title</h1>')
        self.history = dict(revision="sample", files=[], pages={"index.html": ["old"]})

    def test_unlinked_fragment_is_required_on_the_same_page(self):
        (self.site / "other.html").write_text('<a name="old"></a>')
        self.assertFalse(check_site(self.site))
        self.assertIn("index.html#old", check_site(self.site, history=self.history)[0])
        (self.site / "index.html").write_text('<a name="old"></a><h1 id="now">Title</h1>')
        self.assertFalse(check_site(self.site, history=self.history))

    def test_no_ambiguity_or_theme_control_substitution(self):
        page = self.site / "index.html"
        page.write_text('<a name="old"></a><span id="old"></span>')
        self.assertIn("got 2", check_site(self.site, history=self.history)[0])
        self.history["pages"]["index.html"] = ["__nav_1"]
        page.write_text('<input type="checkbox" class="md-nav__toggle" id="__nav_1">')
        self.assertIn("got 0", check_site(self.site, history=self.history)[0])
        page.write_text('<a id="__nav_1"></a>')
        self.assertFalse(check_site(self.site, history=self.history))

    def test_removed_locale_and_download_even_without_fragments(self):
        self.history["pages"] = {"pl/index.html": []}
        self.history["files"] = ["pl/doc/Old.json"]
        errors = check_site(self.site, history=self.history)
        self.assertEqual(len(errors), 2)
        self.assertIn("pl/index.html", errors[0])
        self.assertIn("pl/doc/Old.json", errors[1])

    def test_capture_is_reproducible_and_preserves_case_and_named_anchors(self):
        import gzip
        import json
        from public_targets import capture

        with tempfile.TemporaryDirectory() as output:
            (self.site / "cs").mkdir()
            (self.site / "cs/index.html").write_text('<a name="Žába"></a>')
            (self.site / "cs/Old.json").write_text("{}")
            (self.site / "assets").mkdir()
            (self.site / "assets/theme.js").write_text("")
            first, second = (Path(output) / name for name in ("a.gz", "b.gz"))
            for path in (first, second):
                capture(self.site, "a" * 40, path)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            history = json.loads(gzip.decompress(first.read_bytes()))
            self.assertEqual(history["files"], ["cs/Old.json"])
            self.assertEqual(history["pages"]["cs/index.html"], ["Žába"])
            self.assertFalse(check_site(self.site, history=history))
            history["files"] = ["cs/old.json"]
            self.assertIn("cs/old.json", check_site(self.site, history=history)[0])
            with self.assertRaises(FileExistsError):
                capture(self.site, "a" * 40, first)
