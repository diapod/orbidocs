"""Exercise the real Material and static-i18n templates on a clean site."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from site_discovery import LANGS, ROOT, projection, verify, verify_search


class MaterialPublication(unittest.TestCase):
    def test_clean_build_with_fallback_and_identical_translations(self):
        repo = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            stage, site = work / "docs", work / "site"
            for lang in LANGS:
                directory = stage / lang
                directory.mkdir(parents=True)
                (directory / "index.md").write_text(f"# {lang}")
                (directory / "shared.md").write_text("# Shared")
                if lang != "cs":
                    (directory / "other.md").write_text(f"# Other {lang}")
            shutil.copytree(repo / "overrides", work / "overrides")
            shutil.copyfile(repo / "scripts/site_discovery.py", work / "site_discovery.py")
            (work / "mkdocs.yml").write_text(f"""site_name: Test
site_url: {ROOT}
theme:
  name: material
  custom_dir: overrides
hooks:
  - site_discovery.py
plugins:
  - search:
  - i18n:
      docs_structure: folder
      languages:
        - {{locale: en, name: English, default: true}}
        - {{locale: cs, name: Czech}}
        - {{locale: pl, name: Polish}}
""")
            subprocess.run([sys.executable, "-m", "mkdocs", "build", "--quiet"],
                           cwd=work, check=True)
            result = verify(site, *projection(stage))
            self.assertEqual((result["pages"], result["locations"], result["alternates"]),
                             (9, 6, 18))
            xml = (site / "sitemap.xml").read_text()
            self.assertNotIn(ROOT + "cs/other/", xml)
            self.assertNotIn(ROOT + "pl/shared/", xml)
            self.assertIn(ROOT + "pl/other/", xml)
            html = (site / "cs/other/index.html").read_text()
            self.assertIn(f'rel="canonical" href="{ROOT}other/"', html)
            self.assertIn('role="dialog" aria-label="Vyhledávání"', html)
            for lang in LANGS:
                self.assertIn(f'hreflang="{lang}"', html.split("</head>")[1])
            (site / "robots.txt").write_text("Sitemap: /sitemap.xml")
            with self.assertRaisesRegex(ValueError, "robots"):
                verify(site, *projection(stage))


class SearchField(unittest.TestCase):
    def test_missing_duplicate_or_mandatory_search_fails_the_gate(self):
        query = '<input data-md-component="search-query">'
        for html in ("", query * 2, query[:-1] + " required>",
                     query.replace("<input", '<input aria-required="true"')):
            with self.subTest(html=html), self.assertRaisesRegex(ValueError, "optional"):
                verify_search(html, "index.html")


if __name__ == "__main__":
    unittest.main()
