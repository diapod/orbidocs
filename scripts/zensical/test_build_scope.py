"""Rendering policy for Git changes, including pushes after a skipped publication."""

import json
import os
import subprocess
import unittest
from unittest.mock import patch

from build_scope import changed, compare, mechanism


class RendererSelection(unittest.TestCase):
    def test_content_and_runbooks_stay_on_classic(self):
        for path in ("README.md", "doc/faq.md", "doc/schemas/example.json",
                     "doc/project/.nav.yml", "scripts/zensical/S17.md",
                     "scripts/sync-node-schemas.py", "scripts/validate-json-schemas.sh"):
            with self.subTest(path=path):
                self.assertFalse(mechanism(path))

    def test_build_inputs_require_comparison(self):
        for path in ("Makefile", "main.py", "mkdocs.i18n.yml", ".nav.yml",
                     "requirements-docs.txt", "styles/extra.css", "overrides/nav.html",
                     "scripts/build-i18n-docs.py", "scripts/zensical/ci.mk",
                     "scripts/generate-schema-docs.py", "scripts/site_discovery.py",
                     "scripts/capability_registry_docs.py", "scripts/check-capability-registry.py",
                     "scripts/search-morphology/data/cs-NOTICE.md",
                     ".github/workflows/orbidocs-pages.yml"):
            with self.subTest(path=path):
                self.assertTrue(mechanism(path))

    def test_complete_diff_including_deleted_name_and_unusual_paths(self):
        before = "a" * 40
        paths = b"doc/page.md\0" * 400 + b"doc/a\nb.md\0scripts/zensical/old.py\0"
        with patch("build_scope.subprocess.check_output", return_value=paths) as git:
            self.assertTrue(compare("push", {"before": before}, "refs/heads/main"))
            git.assert_called_once_with(["git", "diff", "--no-renames", "--name-only",
                                         "-z", before, "HEAD", "--"])

    def test_pr_compares_with_base_and_dispatch_requests_both(self):
        with patch("build_scope.changed", return_value=["doc/page.md"]) as diff:
            self.assertTrue(compare("workflow_dispatch", {}, "refs/heads/public"))
            self.assertFalse(compare("pull_request", {"pull_request": {"base": {"sha": "base"}}},
                                     "refs/pull/42/merge"))
            diff.assert_called_once_with("base")

    def test_first_push_and_unavailable_base(self):
        with patch("build_scope.subprocess.check_output", return_value=b"Makefile\0") as git:
            self.assertIn("Makefile", changed("0" * 40))
            self.assertEqual(git.call_args.args[0][1], "ls-tree")
        with self.assertRaises(ValueError):
            changed("")
        with patch("build_scope.subprocess.check_output", side_effect=subprocess.CalledProcessError(1, "git")):
            with self.assertRaises(subprocess.CalledProcessError):
                changed("b" * 40)

    @patch.dict(os.environ, GITHUB_REPOSITORY="org/docs")
    def test_public_rechecks_changes_since_previous_success(self):
        payload = {"before": "b" * 40}
        for earlier, expected in ((b"doc/page.md\0", False), (b"styles/old.css\0", True)):
            responses = [json.dumps({"workflow_runs": [{"head_sha": "a" * 40}]}),
                         b"doc/page.md\0", earlier]
            with patch("build_scope.subprocess.check_output", side_effect=responses) as run:
                self.assertEqual(compare("push", payload, "refs/heads/public"), expected)
                self.assertIn("branch=public&status=success", run.call_args_list[0].args[0][-1])
                self.assertIn("a" * 40, run.call_args.args[0])
