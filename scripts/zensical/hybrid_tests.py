"""Run explicitly with the Material interpreter. The S1 environment stays independent."""

from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest

import hybrid


class Hybrid(unittest.TestCase):
    def test_index_order_keeps_default_then_cs_then_pl(self):
        files = [Path(p) for p in ("pl/index.md", "doc/Z.md", "doc/README.md",
                                   "cs/index.md", "doc/A.md", "index.md", "doc/a/z.md")]
        ordered = [hybrid.route(f) for f in sorted(files, key=hybrid.order)]
        self.assertEqual(ordered, ["", "doc/", "doc/A/", "doc/Z/", "doc/a/z/", "cs/", "pl/"])

    def test_deduplication_preserves_context_and_distinct_metadata(self):
        base = dict(location="doc/#h", text="same", title="A")
        cs = dict(base, location="cs/doc/#h")
        other = [dict(cs, location="pl/more/doc/#h"), dict(cs, location="pl/doc/#x"),
                 dict(cs, tags=["different"]), dict(cs, title="B"), dict(cs, text="new")]
        self.assertEqual(list(hybrid.shared([base, cs, *other])), [base, *other])

    def test_article_drops_shell_and_preserves_search_exclusions(self):
        heading = '<h1 id="h">H</h1>'
        body = heading + '<p>text</p><p data-search-exclude>hidden</p>'
        wrapper = '<a id="__skip" tabindex="-1"></a><div class="emergat-faq" lang="cs">'
        html = 'nav' + hybrid.ARTICLE + wrapper + body + '</div></article>footer'
        self.assertEqual(hybrid.article(html), body)
        index = hybrid.search_index()
        page = SimpleNamespace(content=hybrid.article(html), url="a/", meta={}, toc=[])
        index.add_entry_from_context(page)
        self.assertEqual(index.entries, [dict(location="a/", title="H", text="<p>text</p>")])
        page.meta = {"search": {"exclude": True}}
        index.add_entry_from_context(page)
        self.assertEqual(len(index.entries), 1)
        for invalid in [html + html, html.replace(heading, ""), html.replace("</article>", "")]:
            with self.assertRaises(ValueError):
                hybrid.article(invalid)

    def test_no_in_place_build_or_existing_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            project = root / "input"
            project.mkdir()
            (project / "result.json").write_text(
                '{"scope":"all","separator":"off","exit":0,"items":0,"macro_errors":0}')
            with self.assertRaises(ValueError):
                hybrid.build(project, project / "site")
            with self.assertRaises(FileExistsError):
                hybrid.build(project, root)


if __name__ == "__main__":
    unittest.main()
