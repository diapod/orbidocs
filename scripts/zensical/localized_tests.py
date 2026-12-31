"""Small S3 checks under the Material interpreter. No browser or build required."""

import json
from pathlib import Path
import tempfile
import unittest

from assemble import mount, switches
from check_locales import alternatives, primary
from hybrid import ARTICLE, CONFIG, DISCO, HEADER
from localized import BLOB, classify, destination


class Localized(unittest.TestCase):
    def test_links_are_checked_before_rewriting(self):
        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp)
            (docs / "in-tree.md").touch()

            def resolve(target):
                return destination(target, docs / "doc/test.md", docs, {"a.rs"}, "rev")

            self.assertEqual(resolve("orbidocs:in-tree.md#x"), "../in-tree.md#x")
            self.assertEqual(resolve("node:a.rs#x"), BLOB + "rev/a.rs#x")
            for bad in ("node:unknown", "node:../a.rs", "orbidocs:missing", "orbidocs:/in-tree.md"):
                with self.assertRaises(ValueError):
                    resolve(bad)

    def test_unclassified_warning_stops_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            fixture = Path(tmp)
            (fixture / "docs").mkdir()
            (fixture / "docs/p.md").write_text("[x](node:a.rs)\n")
            log = fixture / "build.log"
            log.write_text("Warning: page does not exist\n╭─[ p.md:1:5 ]\n")
            self.assertEqual(classify(fixture), {"node": 1})
            log.write_text(log.read_text() + "Warning: new diagnostic\n")
            with self.assertRaises(ValueError):
                classify(fixture)

    def test_local_navigation_global_search_and_fallback_language(self):
        for url, prefix, root in (("cs/", "./", ".."), ("cs/doc/x/", "../../", "../../..")):
            config = json.dumps(dict(base=prefix[:-1], search=prefix + DISCO))
            logo = '<filter id="orbiplex-logo-rough"></filter><path filter="url(#orbiplex-logo-rough)">'
            html = ('<html lang="cs"><head></head>' + HEADER + logo +
                    '<label class="md-nav__title" for="__drawer">' + logo + '</label>' + ARTICLE +
                    '<script id="__config" type="application/json">' + config +
                    '</script><a href="../y/">Y</a></body>')
            result = mount(html, url, fallback={url})
            self.assertEqual(result.count('id="orbiplex-logo-rough"'), 1)
            self.assertIn('filter="url(#orbiplex-logo-rough-drawer)"', result)
            self.assertIn('lang="en">', result.split("<article", 1)[1])
            self.assertIn('href="../y/"', result)
            settings = json.loads(CONFIG.search(result)[1])
            self.assertEqual(settings, dict(base=root, search=root + "/" + DISCO))
            self.assertNotIn('<link rel="alternate"', result)
            alternatives(result, "/" + url.rstrip("/"), "cs")

    def test_switch_cannot_silently_return_to_home(self):
        menu = switches("pl", "doc/x/", "../../../")
        alternatives(menu, "/pl/doc/x", "pl")
        with self.assertRaises(ValueError):
            alternatives(menu.replace("cs/doc/x/", "cs/"), "/pl/doc/x", "pl")

    def test_active_branch_is_not_the_current_page(self):
        nav = ('md-nav--primary"><a href="../" class="md-nav__link">'
               '<a href="./" class="md-nav__link md-nav__link--active" aria-current="page">')
        self.assertEqual(primary(nav, "/pl/doc", True), ["/pl", "/pl/doc"])
        with self.assertRaises(ValueError):
            primary(nav.replace('aria-current="page"', ""), "/pl/doc", True)


if __name__ == "__main__":
    unittest.main()
