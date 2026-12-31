"""Small comparisons of the two rendered sites. No browser required."""

from pathlib import Path
import tempfile
import unittest

from assemble import MERMAID, diagram_text, separate_logos, switches
from check_locales import accessible_views
from parity import check_sites, compare


class Parity(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.old = Path(tmp.name) / "material"
        self.new = Path(tmp.name) / "classic"
        for site in (self.old, self.new):
            site.mkdir()
            (site / "index.html").write_text('<h1 id="a">Home</h1>')

    def test_fragment_identity_includes_path_case_tag_and_heading(self):
        (self.old / "A.html").write_text('<h2 id="x">A &amp; B</h2>')
        page = self.new / "A.html"
        page.write_text('<h2 id="x">A   &amp; <strong>B</strong></h2>')
        self.assertEqual(compare(self.old, self.new)["classic"]["headings"], 2)
        for html in ('<h2 id="X">A &amp; B</h2>', '<h3 id="x">A &amp; B</h3>',
                     '<h2 id="x">Other</h2>', '<span id="x"></span>'):
            page.write_text(html)
            with self.assertRaisesRegex(ValueError, "changed fragments"):
                compare(self.old, self.new)
        page.rename(self.new / "other.html")
        with self.assertRaisesRegex(ValueError, "routes"):
            compare(self.old, self.new)

    def test_named_target_and_nav_lookalike_remain_public(self):
        for html in ('<a name="a"></a>', '<a id="__nav_1"></a>'):
            (self.old / "index.html").write_text(html)
            (self.new / "index.html").write_text("")
            with self.assertRaisesRegex(ValueError, "changed fragments"):
                compare(self.old, self.new)

    def test_menu_controls_are_separate_and_cannot_mask_content(self):
        menu = '<input class="md-nav__toggle" type="checkbox" id="__nav_1">'
        (self.old / "index.html").write_text(menu)
        with self.assertRaisesRegex(ValueError, "control"):
            compare(self.old, self.new)
        (self.new / "index.html").write_text(menu + '<a name="__nav_1"></a>')
        with self.assertRaisesRegex(ValueError, "obscures"):
            compare(self.old, self.new)
        (self.new / "index.html").write_text(menu * 2)
        with self.assertRaisesRegex(ValueError, "Duplicate navigation"):
            compare(self.old, self.new)

    def test_self_comparison_and_different_maps_are_refused(self):
        with self.assertRaisesRegex(ValueError, "independent"):
            check_sites(self.new, self.new)
        (self.old / "sitemap.xml").write_text("<urlset/>")
        (self.new / "sitemap.xml").write_text("<urlset></urlset>")
        with self.assertRaisesRegex(ValueError, "sitemap.xml"):
            check_sites(self.old, self.new)

    def test_duplicate_logo_repair_does_not_allow_arbitrary_duplicates(self):
        logo = '<filter id="orbiplex-logo-rough"></filter><path filter="url(#orbiplex-logo-rough)">'
        html = logo + '<label class="md-nav__title" for="__drawer">' + logo + "</label>"
        (self.old / "index.html").write_text(html)
        (self.new / "index.html").write_text(separate_logos(html))
        self.assertEqual(compare(self.old, self.new)["classic"]["repeated"], 0)
        (self.new / "index.html").write_text(html)
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            compare(self.old, self.new)

    def test_text_diagram_links_are_local_and_escaped(self):
        pattern = '<pre class="mermaid"><code>click X "{}" "A &amp; B"</code></pre>'

        def render(href):
            return diagram_text(MERMAID.fullmatch(pattern.format(href)), "pl")

        html = render("../../project/item/")
        self.assertIn('<a href="../../project/item/">A &amp; B</a>', html)
        self.assertEqual(html.count("A &amp; B"), 3)
        with self.assertRaisesRegex(ValueError, "Mermaid"):
            render("//example.invalid/")

    def test_accessible_views_must_stay_in_sync(self):
        diagram = '<pre class="mermaid"><code>click X "../../project/a/" "A"</code></pre>'
        match = MERMAID.fullmatch(diagram)
        html = (switches("cs", "", "../") +
                '<div class="md-search-result__meta" role="status" aria-atomic="true"></div>' +
                diagram_text(match, "cs"))
        accessible_views(html, "/cs", "cs", [match[1]])
        for remove in ("aktuální jazyk", 'role="status"', 'href="../../project/a/"',
                       '<summary lang="cs">', '<pre>click X'):
            with self.subTest(remove=remove), self.assertRaises(ValueError):
                accessible_views(html.replace(remove, ""), "/cs", "cs", [match[1]])
