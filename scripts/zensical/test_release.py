"""Pages promotion is a choice of reviewed bytes, independent of both builders."""

import json
import os
import shutil
import tarfile
import unittest
from unittest.mock import patch

from pages_size import measure
from release import (PAIR, PUBLIC_PAIR, SCHEMA, TARGETS, check_run, checksum, contents,
                     main, prepare, select)
from transition import inventory
from transition_tests import Sites


class Release(Sites):
    def setUp(self):
        super().setUp()
        self.source = dict(repository="org/docs", revision="a" * 40, run="42")
        self.base = self.output.parent / "published.tar"
        with self.base.open("xb") as stream:
            measure(self.material, stream)
        self.dest = self.output.parent / "selected"

    def package(self):
        # The full source and publication privacy gates run on the real builds.
        with patch("release.subprocess.run") as privacy:
            pin = prepare(self.material, self.classic, self.base, self.output, self.source, "41")
        self.assertEqual([call.args[0][-1].name for call in privacy.call_args_list],
                         list(TARGETS))
        return pin

    def test_verify_only_and_exact_first_and_return_archives(self):
        pin = self.package()
        report = select(self.output, pin, self.source, "verify", self.dest)
        self.assertFalse(self.dest.exists())
        self.assertEqual(report["published_sha256"], checksum(self.base))
        for name, site in zip(TARGETS, (self.classic, self.material)):
            dest = self.output.parent / name
            select(self.output, pin, self.source, name, dest)
            tar = dest / "artifact.tar"
            self.assertEqual(list(dest.iterdir()), [tar])
            self.assertEqual(checksum(tar), checksum(self.output / f"{name}.tar"))
            self.assertEqual(contents(tar), inventory(site) | report["targets"][name]["retained"])

    def test_failed_privacy_check_never_yields_manifest(self):
        with patch("release.subprocess.run", side_effect=RuntimeError("privacy")):
            with self.assertRaisesRegex(RuntimeError, "privacy"):
                prepare(self.material, self.classic, self.base, self.output, self.source, "41")
        self.assertFalse((self.output / "manifest.json").exists())

    def test_publication_drift_stops_packaging(self):
        (self.material / "404.html").write_text("changed")
        with self.assertRaisesRegex(ValueError, "published"):
            self.package()
        self.assertFalse((self.output / "manifest.json").exists())

    def test_wrong_digest_source_or_target_has_no_upload(self):
        pin = self.package()
        for bad, source, op in (("0" * 64, self.source, "rollback"),
                                (pin, dict(self.source, run="43"), "classic"),
                                (pin, dict(self.source, revision="b" * 40), "verify"),
                                (pin, self.source, "latest")):
            with self.subTest(op=op), self.assertRaises(ValueError):
                select(self.output, bad, source, op, self.dest)
        self.assertFalse(self.dest.exists())

    def test_cannot_switch_without_intact_return(self):
        pin = self.package()
        (self.output / "rollback.tar").write_bytes((self.output / "classic.tar").read_bytes())
        with self.assertRaisesRegex(ValueError, "rollback"):
            select(self.output, pin, self.source, "classic", self.dest)
        self.assertFalse(self.dest.exists())

    def test_rollback_does_not_depend_on_classic(self):
        pin = self.package()
        (self.output / "classic.tar").unlink()
        select(self.output, pin, self.source, "rollback", self.dest)
        self.assertEqual(checksum(self.dest / "artifact.tar"), checksum(self.output / "rollback.tar"))

    def test_after_branch_advance_only_the_pinned_return_can_deploy(self):
        pin = self.package()
        env = dict(GITHUB_REPOSITORY="org/docs", GITHUB_REF="refs/heads/public",
                   GITHUB_EVENT_NAME="workflow_dispatch", GITHUB_RUN_ATTEMPT="1",
                   GITHUB_STEP_SUMMARY=str(self.dest.parent / "summary"),
                   RUNNER_TEMP=str(self.dest.parent), GITHUB_SHA="b" * 40,
                   SOURCE_RUN="42", MANIFEST_SHA256=pin, APPROVED_PAIR=pin)
        run = dict(id=42, head_repository=dict(full_name="org/docs"), head_branch="public",
                   head_sha=self.source["revision"], event="workflow_dispatch",
                   path=".github/workflows/orbidocs-schema-validation.yml",
                   status="completed", conclusion="success", run_attempt=1)

        def fetch(argv, check):
            self.assertEqual(argv[:-1], ["gh", "run", "download", "42", "-R", "org/docs",
                                         "--name", "orbidocs-pages-pair", "--dir"])
            shutil.copytree(self.output, argv[-1], dirs_exist_ok=True)

        with (patch.dict(os.environ, env, clear=True),
              patch("release.subprocess.check_output", return_value=json.dumps(run)),
              patch("release.subprocess.run", side_effect=fetch) as download):
            with patch("sys.argv", ["release.py", "classic"]), self.assertRaises(ValueError):
                main()
            download.assert_not_called()
            with patch("sys.argv", ["release.py", "rollback"]):
                main()
            self.assertEqual(checksum(self.dest / "artifact.tar"), checksum(self.output / "rollback.tar"))

    def test_manifest_must_match_archive_inventory(self):
        self.package()
        path = self.output / "manifest.json"
        report = json.loads(path.read_bytes())
        report["targets"]["rollback"]["original"] = "0" * 64
        path.write_text(json.dumps(report))
        with self.assertRaisesRegex(ValueError, "original"):
            select(self.output, checksum(path), self.source, "rollback", self.dest)

    def test_links_duplicates_and_nonlocal_members_refused_without_unpacking(self):
        for name, kind in (("./index.html", tarfile.REGTYPE), ("./dir", tarfile.SYMTYPE),
                           ("./other", tarfile.LNKTYPE), ("./../other", tarfile.REGTYPE),
                           ("/index.html", tarfile.REGTYPE), ("./.hidden", tarfile.REGTYPE)):
            with self.subTest(name=name):
                with tarfile.open(self.base, "w") as archive:
                    archive.addfile(tarfile.TarInfo("./index.html"))
                    info = tarfile.TarInfo(name)
                    info.type = kind
                    archive.addfile(info)
                with self.assertRaises(ValueError):
                    contents(self.base)


class PublicPair(Sites):
    def setUp(self):
        super().setUp()
        self.tmp = self.output.parent
        self.root = self.tmp / "material"
        shutil.copytree(self.material, self.root / "output/html-i18n")
        shutil.copytree(self.classic, self.tmp / "classic/output/html-zensical")
        self.source = dict(repository="org/docs", revision="a" * 40, run="42")
        self.env = dict(PATH=os.environ["PATH"], GITHUB_REPOSITORY="org/docs",
                        GITHUB_REF="refs/heads/public",
                        GITHUB_EVENT_NAME="push", GITHUB_RUN_ATTEMPT="1", GITHUB_RUN_ID="42",
                        GITHUB_SHA=self.source["revision"], RUNNER_TEMP=str(self.tmp),
                        GITHUB_STEP_SUMMARY=str(self.tmp / "summary"),
                        APPROVED_PAIR="", PAGES_MODE="publish")

    def run_package(self, **changes):
        with (patch.dict(os.environ, self.env | changes, clear=True),
              patch("sys.argv", ["release.py", "package"]), patch("release.ROOT", self.root),
              patch("release.subprocess.run") as privacy):
            main()
            self.assertEqual(privacy.call_count, 2)
        pair = self.tmp / PAIR
        pin = checksum(pair / "manifest.json")
        self.assertIn(pin, (self.tmp / "summary").read_text())
        return pair, pin

    def test_push_stages_classic_and_manual_return_recovers_same_revision(self):
        pair, pin = self.run_package()
        self.assertEqual(checksum(self.tmp / "selected/artifact.tar"), checksum(pair / "classic.tar"))
        with self.assertRaisesRegex(ValueError, "identity"):
            select(pair, pin, self.source, "verify", self.output, SCHEMA)
        report = select(pair, pin, self.source, "rollback", self.output, PUBLIC_PAIR)
        self.assertNotIn("published_sha256", report)
        self.assertEqual(checksum(self.output / "artifact.tar"), checksum(pair / "rollback.tar"))
        self.assertEqual(contents(self.output / "artifact.tar"),
                         inventory(self.material) | report["targets"]["rollback"]["retained"])

    def test_frozen_rehearsal_saves_pair_without_pages_upload(self):
        pair, pin = self.run_package(GITHUB_EVENT_NAME="workflow_dispatch", PAGES_MODE="verify",
                                     APPROVED_PAIR="b" * 64)
        select(pair, pin, self.source, "verify", self.output, PUBLIC_PAIR)
        self.assertFalse((self.tmp / "selected").exists())
        self.assertFalse(self.output.exists())

    def test_manual_publish_can_be_restored_by_the_transition_workflow(self):
        pair, pin = self.run_package(GITHUB_EVENT_NAME="workflow_dispatch")
        run = dict(id=42, head_repository=dict(full_name="org/docs"), head_branch="public",
                   head_sha=self.source["revision"], event="workflow_dispatch",
                   path=".github/workflows/orbidocs-pages.yml",
                   status="completed", conclusion="success", run_attempt=1)
        self.output.mkdir()
        env = self.env | dict(GITHUB_EVENT_NAME="workflow_dispatch", GITHUB_RUN_ID="43",
                              GITHUB_SHA="b" * 40, SOURCE_RUN="42", MANIFEST_SHA256=pin,
                              APPROVED_PAIR=pin, RUNNER_TEMP=str(self.output))

        def fetch(argv, check):
            self.assertEqual(argv[-3:-1], [PAIR, "--dir"])
            shutil.copytree(pair, argv[-1], dirs_exist_ok=True)

        with (patch.dict(os.environ, env, clear=True), patch("sys.argv", ["release.py", "rollback"]),
              patch("release.subprocess.check_output", return_value=json.dumps(run)),
              patch("release.subprocess.run", side_effect=fetch)):
            main()
        self.assertEqual(checksum(self.output / "selected/artifact.tar"), checksum(pair / "rollback.tar"))

    def test_no_packaging_outside_public_or_during_publication_freeze(self):
        for changes in (dict(GITHUB_REF="refs/heads/main"), dict(GITHUB_RUN_ATTEMPT="2"),
                        dict(GITHUB_EVENT_NAME="pull_request"), dict(PAGES_MODE="rollback"),
                        dict(APPROVED_PAIR="b" * 64), dict(APPROVED_PAIR="invalid"),
                        dict(GITHUB_EVENT_NAME="workflow_dispatch", APPROVED_PAIR="b" * 64)):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.run_package(**changes)
            self.assertFalse((self.tmp / PAIR).exists())
            self.assertFalse((self.tmp / "selected").exists())


class Provenance(unittest.TestCase):
    def test_only_successful_public_producer_at_expected_revision(self):
        run = dict(id=41, head_repository=dict(full_name="org/docs"), head_branch="public",
                   head_sha="abc", path=".github/workflows/orbidocs-pages.yml", event="push",
                   status="completed", conclusion="success", run_attempt=1)
        check_run(run, "org/docs", "41", "abc", True)
        for event in ("push", "workflow_dispatch"):
            self.assertEqual(check_run(run | dict(event=event), "org/docs", "41", "abc", False),
                             PUBLIC_PAIR)
        for changes in (dict(head_branch="main"), dict(head_sha="def"), dict(path="other"),
                        dict(event="pull_request"), dict(head_repository=dict(full_name="fork/docs")),
                        dict(id=42), dict(status="in_progress"), dict(conclusion="failure"),
                        dict(run_attempt=2)):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                check_run(run | changes, "org/docs", "41", "abc", True)
        validation = run | dict(path=".github/workflows/orbidocs-schema-validation.yml")
        with self.assertRaises(ValueError):
            check_run(validation, "org/docs", "41", "abc", False)
        self.assertEqual(check_run(dict(validation, event="workflow_dispatch"),
                                   "org/docs", "41", "abc", False), SCHEMA)

    def test_no_download_without_explicit_release_scope(self):
        env = dict(GITHUB_REF="refs/heads/public", GITHUB_EVENT_NAME="workflow_dispatch",
                   GITHUB_SHA="a" * 40, RUNNER_TEMP="unused", SOURCE_RUN="42", GITHUB_RUN_ATTEMPT="1",
                   MANIFEST_SHA256="b" * 64)
        for changes in ({}, dict(APPROVED_PAIR="wrong"),
                        dict(APPROVED_PAIR="b" * 64, GITHUB_EVENT_NAME="push"),
                        dict(APPROVED_PAIR="b" * 64, GITHUB_RUN_ATTEMPT="2"),
                        dict(APPROVED_PAIR="b" * 64, GITHUB_REF="refs/heads/main")):
            with patch.dict(os.environ, env | changes, clear=True), patch("release.download") as read, \
                    patch("sys.argv", ["release.py", "classic"]), self.assertRaises(ValueError):
                main()
            read.assert_not_called()
