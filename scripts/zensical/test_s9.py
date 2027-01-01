"""Regression cases for menu whitespace and the Pages size budget."""

from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from compact import ARTICLE, END, LIST, PRIMARY, compact
from pages_size import LIMIT, WARNING, check, report


class Navigation(unittest.TestCase):
    def test_only_template_gaps_change(self):
        head = b'<script>\n   </script>' + PRIMARY + b'>\n  <label>\n   </label>' + LIST
        label = b'<span>  a  b\n  </span> <code><span>\n  </span></code>'
        tail = END + ARTICLE + b'><pre><a>\n    </a></pre><div>\n  </div>'
        page = head + b' \n    \n <li>\n  ' + label + b'</li>' + tail
        expected = head + b'\n<li>\n' + label + b'</li>' + tail
        self.assertEqual(compact(page), expected)
        self.assertEqual(compact(expected), expected)
        self.assertEqual(compact(label), label)

    def test_english_fallback(self):
        page = PRIMARY + b'>' + LIST + b'\n  <li>Item</li>' + END + ARTICLE + b' lang="en">'
        self.assertEqual(compact(page), page.replace(b'\n  <li>', b'\n<li>'))

    def test_unfamiliar_toc_markup_keeps_the_whole_menu(self):
        page = PRIMARY + b'>' + LIST + b'\n  <li><kbd>\n   </kbd></li>' + END + ARTICLE + b'>'
        self.assertEqual(compact(page), page)

    def test_template_drift_fails_before_article(self):
        for menu in (b"", PRIMARY + LIST):
            with self.subTest(menu=menu), self.assertRaises(ValueError):
                compact(menu + ARTICLE + END)


class PagesSize(unittest.TestCase):
    def test_both_budgets_and_warning_boundary(self):
        for metric in ("site_bytes", "tar_bytes"):
            for size in (WARNING - 1, WARNING, LIMIT - 1, LIMIT, LIMIT + 1):
                row = dict(site_bytes=1, tar_bytes=1)
                row[metric] = size
                with self.subTest(metric=metric, size=size), redirect_stderr(StringIO()) as log:
                    self.assertEqual(check({"rollback": row}), size < LIMIT)
                    prefix = "::error::" if size >= LIMIT else "::warning::"
                    self.assertEqual(f"{prefix}rollback {metric}" in log.getvalue(), size >= WARNING)

    def test_counts_real_archive_padding_and_assets(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_bytes(b"hello")
            (root / "site.css").write_bytes(b"x" * 123)
            expected = dict(files=2, html_bytes=5, site_bytes=128, tar_bytes=10240)
            with patch.dict("os.environ", TAR_OPTIONS="--gzip"):
                self.assertEqual(report(root), {"material": expected})
            (root / "link").symlink_to(root / "site.css")
            with self.assertRaisesRegex(ValueError, "symlink"):
                report(root)

    def test_no_success_from_missing_site_or_failed_tar(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(ValueError):
                report(root)
            (root / "index.html").write_bytes(b"hello")
            with patch("pages_size.subprocess.Popen") as popen:
                child = popen.return_value.__enter__.return_value
                child.stdout.read.side_effect = [b"partial", b""]
                child.wait.return_value = child.returncode = 1
                with self.assertRaises(subprocess.CalledProcessError):
                    report(root)
