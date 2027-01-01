"""A content push has one verified archive and cannot stand in for a pair."""

import json
import os
import shutil
from unittest.mock import patch

import release
from transition import inventory
from transition_tests import Sites


class Standalone(Sites):
    def setUp(self):
        super().setUp()
        self.root = self.output.parent
        self.site = self.root / "output/html-zensical"
        self.site.parent.mkdir()
        self.classic.rename(self.site)
        # Supply only the pinned stylesheet from a simulated package.
        self.css = next(iter(self.pins))
        templates = self.root / "templates"
        (templates / self.css).parent.mkdir(parents=True)
        (self.material / self.css).rename(templates / self.css)
        shutil.rmtree(self.material)
        dist = self.enterContext(patch("transition.distribution"))
        dist.return_value.locate_file.return_value = templates
        self.enterContext(patch("release.ROOT", self.root))
        self.env = dict(PATH=os.environ["PATH"], GITHUB_REPOSITORY="org/docs",
                        GITHUB_REF="refs/heads/public", GITHUB_EVENT_NAME="push",
                        GITHUB_RUN_ATTEMPT="1", GITHUB_RUN_ID="42", GITHUB_SHA="a" * 40,
                        RUNNER_TEMP=str(self.root), GITHUB_STEP_SUMMARY=str(self.root / "summary"),
                        APPROVED_PAIR="", PAGES_MODE="publish")
        self.single = self.root / release.CLASSIC
        self.artifact = self.root / "selected/artifact.tar"

    def run_cli(self, command, **changes):
        with (patch.dict(os.environ, self.env | changes, clear=True),
              patch("sys.argv", ["release.py", command])):
            release.main()

    def publish(self):
        with patch("release.subprocess.run") as privacy:
            self.run_cli("standalone")
            self.assertEqual(privacy.call_count, 1)
        return release.checksum(self.single / "manifest.json")

    def test_only_checked_classic_and_cached_css_are_uploaded(self):
        pin = self.publish()
        self.assertIn(pin, (self.root / "summary").read_text())
        self.assertFalse((self.root / release.PAIR).exists())
        self.assertEqual(sorted(p.name for p in self.single.iterdir()), ["classic.tar", "manifest.json"])
        self.assertEqual(release.contents(self.artifact), inventory(self.site) | self.pins)
        self.assertEqual(release.checksum(self.artifact), release.checksum(self.single / "classic.tar"))
        source = dict(repository="org/docs", revision="a" * 40, run="42")
        release.verify(self.single, pin, source, "verify", release.SINGLE)
        with self.assertRaises(ValueError):
            release.verify(self.single, pin, source, "rollback", release.SINGLE)
        with self.assertRaises(ValueError):
            release.verify(self.single, pin, source, "classic", release.PUBLIC_PAIR)
        (self.single / "classic.tar").write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "TAR bytes"):
            release.verify(self.single, pin, source, "classic", release.SINGLE)

    def test_unknown_asset_or_altered_css_stops_publication(self):
        self.pins[self.css] = "0" * 64
        with self.assertRaisesRegex(ValueError, "cached asset"):
            self.publish()
        self.assertFalse(self.artifact.exists())
        self.assertFalse((self.single / "manifest.json").exists())

    def test_cannot_publish_while_frozen_or_from_another_event(self):
        for overrides in (dict(APPROVED_PAIR="a" * 64), dict(GITHUB_EVENT_NAME="workflow_dispatch"),
                          dict(PAGES_MODE="verify"), dict(GITHUB_REF="refs/heads/main")):
            with self.subTest(overrides=overrides), self.assertRaises(ValueError):
                self.run_cli("standalone", **overrides)
        self.assertFalse(self.single.exists())

    def test_prior_classic_requires_reviewed_pin_and_successful_public_run(self):
        pin = self.publish()
        run = dict(id=42, head_repository=dict(full_name="org/docs"), head_branch="public",
                   head_sha=self.env["GITHUB_SHA"], event="push", status="completed",
                   path=".github/workflows/orbidocs-pages.yml", conclusion="success", run_attempt=1)
        self.output.mkdir()
        env = dict(GITHUB_EVENT_NAME="workflow_dispatch", GITHUB_RUN_ID="43", GITHUB_SHA="b" * 40,
                   SOURCE_RUN="42", MANIFEST_SHA256=pin, RUNNER_TEMP=str(self.output))
        with patch("release.download") as read, self.assertRaises(ValueError):
            self.run_cli("restore-classic", **env)
        read.assert_not_called()

        def fetch(argv, check):
            self.assertEqual(argv[-3:-1], [release.CLASSIC, "--dir"])
            shutil.copytree(self.single, argv[-1], dirs_exist_ok=True)

        def producer(*names, expired=False):
            return patch("release.subprocess.check_output", side_effect=[
                json.dumps(run), json.dumps({"artifacts": [{"name": n, "expired": expired} for n in names]})])

        for names in ((), (release.PAIR, release.CLASSIC)):
            with producer(*names), self.assertRaises(ValueError):
                self.run_cli("restore-classic", **env, APPROVED_PAIR=pin)
        with producer(release.CLASSIC, expired=True), self.assertRaises(ValueError):
            self.run_cli("restore-classic", **env, APPROVED_PAIR=pin)
        with producer(release.CLASSIC), patch("release.subprocess.run", side_effect=fetch):
            self.run_cli("restore-classic", **env, APPROVED_PAIR=pin)
        self.assertEqual(release.checksum(self.output / "selected/artifact.tar"),
                         release.checksum(self.artifact))
