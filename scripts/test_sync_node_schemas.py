#!/usr/bin/env python3

from __future__ import annotations

import importlib.util
import contextlib
import io
import shutil
import tempfile
import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("sync-node-schemas.py")
SPEC = importlib.util.spec_from_file_location("sync_node_schemas", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
SYNC = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SYNC)


class ResolveNodeRootTests(unittest.TestCase):
    def test_case_preparation_contracts_and_fixtures_are_mirrored(self) -> None:
        schemas = tuple("nym-case-key-" + name + ".local.v1.schema.json"
                        for name in ("operation", "state", "provider"))
        fixtures = (
            ("list-exposed.nym-case-key-operation.local.v1.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("abandon.nym-case-key-operation.local.v1.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("exposed.nym-case-key-state.local.v1.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("mixed-abandon.nym-case-key-operation.local.v1.json", SYNC.INVALID_EXAMPLES_DIR, SYNC.INVALID_EXAMPLE_WHITELIST),
        )
        script = SCRIPT.with_name("validate-json-schemas.sh")
        setup, _ = script.read_text().split('\necho "Checking JSON syntax', 1)
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            for name in schemas:
                self.assertIn(name, SYNC.SCHEMA_WHITELIST)
            SYNC.copy_files(schemas, SYNC.SCHEMAS_DIR, target)
            for name, source, whitelist in fixtures:
                self.assertIn(name, whitelist)
                SYNC.copy_files((name,), source, target)
                self.assertEqual((target / name).read_bytes(), (source / name).read_bytes())
                result = subprocess.run(["sh", "-c", setup + '\nschema_for_file "$2"\n', str(script), "--syntax-only", str(source / name)], text=True, capture_output=True, check=False)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("nym-case-key-", result.stdout)

    def test_case_policy_adoption_and_review_fixtures_are_mirrored_and_dispatched(self) -> None:
        script = SCRIPT.with_name("validate-json-schemas.sh")
        setup, _ = script.read_text().split('\necho "Checking JSON syntax..."', 1)
        fixtures = (
            ("shape.whisper-case-authorities.local.v1.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("case.nym-authorship-preview.local.v1.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("duplicate-pins.whisper-case-authorities.local.v1.json", SYNC.INVALID_EXAMPLES_DIR, SYNC.INVALID_EXAMPLE_WHITELIST),
            ("missing-authority-policy.nym-authorship-preview.local.v1.json", SYNC.INVALID_EXAMPLES_DIR, SYNC.INVALID_EXAMPLE_WHITELIST),
        )
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory)
            for name, source, whitelist in fixtures:
                with self.subTest(name=name):
                    self.assertIn(name, whitelist)
                    SYNC.copy_files((name,), source, destination)
                    self.assertEqual((destination / name).read_bytes(), (source / name).read_bytes())
                    result = subprocess.run(["sh", "-c", setup + '\nschema_for_file "$2"\n', str(script), "--syntax-only", str(source / name)], text=True, capture_output=True, check=False)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    suffix = name.split(".", 1)[1].removesuffix(".json")
                    self.assertEqual(result.stdout.strip(), str(SYNC.SCHEMAS_DIR / (suffix + ".schema.json")))

    def test_recipient_offer_workflow_fixtures_are_copied_and_dispatched(self) -> None:
        script = SCRIPT.with_name("validate-json-schemas.sh")
        setup, _ = script.read_text().split('\necho "Checking JSON syntax..."', 1)
        fixtures = (
            ("prepare-authority-policy.whisper-case-workflow-request.local.v1.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("read-authority-policy.whisper-case-workflow-request.local.v1.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("authority-policy-pending.whisper-case-workflow-result.local.v1.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("authority-policy.whisper-case-workflow-result.local.v1.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("read-with-deadline.whisper-case-workflow-request.local.v1.json", SYNC.INVALID_EXAMPLES_DIR, SYNC.INVALID_EXAMPLE_WHITELIST),
            ("policy-without-profile.whisper-case-workflow-request.local.v1.json", SYNC.INVALID_EXAMPLES_DIR, SYNC.INVALID_EXAMPLE_WHITELIST),
            ("prepare-recipient-offer.whisper-case-workflow-request.local.v1.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("prepare-protected-signal-offer.whisper-case-workflow-request.local.v1.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("recipient-offer.whisper-case-workflow-result.local.v1.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("short-reply.whisper-case-workflow-request.local.v1.json", SYNC.INVALID_EXAMPLES_DIR, SYNC.INVALID_EXAMPLE_WHITELIST),
        )
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory)
            for name, source, whitelist in fixtures:
                with self.subTest(name=name):
                    self.assertIn(name, whitelist)
                    SYNC.copy_files((name,), source, destination)
                    self.assertEqual((destination / name).read_bytes(), (source / name).read_bytes())
                    result = subprocess.run(["sh", "-c", setup + '\nschema_for_file "$2"\n', str(script), "--syntax-only", str(source / name)], text=True, capture_output=True, check=False)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    suffix = name.split(".", 1)[1].removesuffix(".json")
                    self.assertEqual(result.stdout.strip(), str(SYNC.SCHEMAS_DIR / (suffix + ".schema.json")))

    def test_minimal_ad_status_fixtures_have_mirrors_and_validator_dispatch(self) -> None:
        script = SCRIPT.with_name("validate-json-schemas.sh")
        setup, _ = script.read_text().split('\necho "Checking JSON syntax..."', 1)
        for name, folder, whitelist in (
            ("minimal.artifact-delivery-status.json", SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
            ("payload-minimal.artifact-delivery-status.json", SYNC.INVALID_EXAMPLES_DIR,
             SYNC.INVALID_EXAMPLE_WHITELIST),
        ):
            self.assertIn(name, whitelist)
            result = subprocess.run(
                ["sh", "-c", setup + '\nschema_for_file "$2"\n',
                 str(script), "--syntax-only", str(folder / name)],
                text=True, capture_output=True, check=False)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), str(SYNC.SCHEMAS_DIR / "artifact-delivery-status.v1.schema.json"))

    def test_private_case_contracts_have_mirrors_and_explicit_dispatch(self) -> None:
        script = SCRIPT.with_name("validate-json-schemas.sh")
        setup, _ = script.read_text().split('\necho "Checking JSON syntax..."', 1)
        for name in ("whisper-pex-key-offer.v1",
                     "whisper-case-authority-policy.v1"):
            self.assertIn(name + ".schema.json", SYNC.SCHEMA_WHITELIST)
            self.assertIn("shape." + name + ".json", SYNC.EXAMPLE_WHITELIST)
            for filename in ("shape." + name + ".json", "refusal." + name + ".json"):
                with self.subTest(filename=filename):
                    result = subprocess.run(
                        ["sh", "-c", setup + '\nschema_for_file "$2"\n',
                         str(script), "--syntax-only", str(SYNC.EXAMPLES_DIR / filename)],
                        text=True, capture_output=True, check=False)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(result.stdout.strip(), str(SYNC.SCHEMAS_DIR / (name + ".schema.json")))

    def test_source_bound_receipts_are_mirrored_and_dispatched_by_version(self) -> None:
        for version in ("v2", "v3"):
            self.assertIn(f"agora-admission-receipt.{version}.schema.json",
                          SYNC.SCHEMA_WHITELIST)
        script = SCRIPT.with_name("validate-json-schemas.sh")
        setup, _ = script.read_text().split('\necho "Checking JSON syntax..."', 1)
        for directory, names in ((SYNC.EXAMPLES_DIR, SYNC.EXAMPLE_WHITELIST),
                                 (SYNC.INVALID_EXAMPLES_DIR, SYNC.INVALID_EXAMPLE_WHITELIST)):
            for example in sorted(directory.glob("*.agora-admission-receipt.v*.json")):
                with self.subTest(example=example.name):
                    self.assertIn(example.name, names)
                    version = example.suffixes[-2].removeprefix(".")
                    completed = subprocess.run(
                        ["sh", "-c", setup + '\nschema_for_file "$2"\n',
                         str(script), "--syntax-only", str(example)],
                        text=True, capture_output=True, check=False)
                    self.assertEqual(completed.returncode, 0, completed.stderr)
                    self.assertEqual(completed.stdout.strip(), str(
                        SYNC.SCHEMAS_DIR / f"agora-admission-receipt.{version}.schema.json"))

    def test_whisper_two_node_fixtures_dispatch_to_exact_contract_versions(self) -> None:
        script = SCRIPT.with_name("validate-json-schemas.sh")
        setup, _ = script.read_text().split('\necho "Checking JSON syntax...', 1)
        fixtures = {
            "eligible.whisper-contextual-source-view.local.v2.json": "whisper-contextual-source-view.local.v2",
            "example.witness-signing-request.local.v4.json": "witness-signing-request.local.v4",
            "invalid/missing-manifest.witness-signing-request.local.v4.json": "witness-signing-request.local.v4",
            "whisper-case-publication-registration.local.v1.json": "whisper-case-publication-registration.local.v1",
            "invalid/inline-evidence.whisper-case-publication-registration.local.v1.json":
                "whisper-case-publication-registration.local.v1",
        }
        for fixture, family in fixtures.items():
            with self.subTest(fixture=fixture):
                example = SYNC.EXAMPLES_DIR / fixture
                self.assertTrue(example.is_file())
                completed = subprocess.run(
                    ["sh", "-c", setup + '\nschema_for_file "$2"\n',
                     str(script), "--syntax-only", str(example)],
                    text=True, capture_output=True, check=True,
                )
                schema = SYNC.SCHEMAS_DIR / (family + ".schema.json")
                self.assertEqual(completed.stdout.strip(), str(schema))

    def test_new_local_nym_examples_have_explicit_validator_dispatch(self) -> None:
        script = SCRIPT.with_name("validate-json-schemas.sh")
        # Invoke the actual shell dispatcher without the full corpus driver.
        setup, driver = script.read_text().split('\necho "Checking JSON syntax..."', 1)
        self.assertTrue(driver)
        for name in (
            "locked.nym-issuance-error.local.v1.json",
            "pending.nym-issuance-readback.local.v1.json",
            "prepare.nym-issuance-prepare.local.v1.json",
            "collect.nym-source-status-acquire.local.v1.json",
            "pending.nym-source-status-result.local.v1.json",
        ):
            with self.subTest(example=name):
                completed = subprocess.run(
                    ["sh", "-c", setup + '\nschema_for_file "$2"\n',
                     str(script), "--syntax-only", str(SYNC.EXAMPLES_DIR / name)],
                    text=True, capture_output=True, check=False,
                )
                self.assertEqual(completed.returncode, 0, completed.stderr)
                schema = name.split(".", 1)[1].removesuffix(".json") + ".schema.json"
                self.assertEqual(completed.stdout.strip(), str(SYNC.SCHEMAS_DIR / schema))

    def test_acceptance_profile_has_an_explicit_mirror_and_schema_dispatch(self) -> None:
        name = "fixture.whisper-source-profile.json"
        self.assertIn(name, SYNC.EXAMPLE_WHITELIST)
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary)
            SYNC.copy_files((name,), SYNC.EXAMPLES_DIR, target)
            self.assertEqual((target / name).read_bytes(), (SYNC.EXAMPLES_DIR / name).read_bytes())
        script = SCRIPT.with_name("validate-json-schemas.sh")
        setup, _ = script.read_text().split('\necho "Checking JSON syntax..."', 1)
        completed = subprocess.run(
            ["sh", "-c", setup + '\nschema_for_file "$2"\n',
             str(script), "--syntax-only", str(SYNC.EXAMPLES_DIR / name)],
            text=True, capture_output=True, check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stdout.strip(), str(SYNC.SCHEMAS_DIR / "whisper-source-profile.v1.schema.json"))

    def test_ordered_case_and_pex_examples_have_real_validator_dispatch(self) -> None:
        script = SCRIPT.with_name("validate-json-schemas.sh")
        setup, _ = script.read_text().split('\necho "Checking JSON syntax..."', 1)
        for stem in ('whisper-case-command.v1', 'artifact-delivery-relay-header.v1', 'whisper-case-registration.v1', 'whisper-case-acceptance.v1', 'whisper-case-status.v1', 'whisper-case-succession-presentation.v1', 'whisper-private-exchange-header.v2'):
            for prefix in ("", "unknown-field."):
                example = prefix + stem + ".json"
                completed = subprocess.run(["sh", "-c", setup + '\nschema_for_file "$2"\n',str(script),"--syntax-only",example],text=True,capture_output=True,check=False)
                self.assertEqual(completed.returncode,0,completed.stderr)
                self.assertEqual(completed.stdout.strip(),str(SYNC.SCHEMAS_DIR / (stem + ".schema.json")))
                names = SYNC.INVALID_EXAMPLE_WHITELIST if prefix else SYNC.EXAMPLE_WHITELIST
                self.assertIn(example,names)

    def test_each_sync_allowlist_names_each_artifact_once(self) -> None:
        for name, values in vars(SYNC).items():
            if name.endswith("_WHITELIST"):
                with self.subTest(allowlist=name):
                    self.assertEqual(len(values), len(set(values)))

    def test_contextual_whisper_and_admission_contracts_copy_to_node_not_middleware(self) -> None:
        # Exercise the actual command from an empty destination. Manually
        # present mirrors must not hide an incorrectly selected whitelist.
        names = (
            "artifact-delivery-relay-header.v1.schema.json",
            "whisper-case-registration.v1.schema.json",
            "whisper-case-acceptance.v1.schema.json",
            "whisper-case-status.v1.schema.json",
            "whisper-case-succession-presentation.v1.schema.json",
            "whisper-private-exchange-header.v2.schema.json",
            "whisper-signal-draft.local.v1.schema.json",
            "nym-authorship-preview.local.v1.schema.json",
            "nym-authorship-sign.local.v1.schema.json",
            "nym-authorship-readback-request.local.v1.schema.json",
            "nym-authorship-readback.local.v1.schema.json",
            "nym-bootstrap-authority-request.local.v1.schema.json",
            "nym-bootstrap-authority-result.local.v1.schema.json",
            "nym-issuer-consent.local.v1.schema.json",
            "nym-issuer-bootstrap-descriptor.local.v1.schema.json",
            "nym-issuer-readback-request.local.v1.schema.json",
            "nym-issuer-consent-result.local.v1.schema.json",
            "nym-issuer-readback.local.v1.schema.json",
            "nym-issuer-error.local.v1.schema.json",
            "whisper-signal.v2.schema.json",
            "whisper-threshold-reached.v2.schema.json",
            "association-room-proposal.v2.schema.json",
            "nym-issuance-prepare.local.v1.schema.json",
            "nym-issuance-operation.local.v1.schema.json",
            "nym-issuance-send.local.v1.schema.json",
            "nym-issuance-reply-offer.local.v1.schema.json",
            "nym-issuance-consent.local.v1.schema.json",
            "nym-issuance-readback.local.v1.schema.json",
            "nym-issuance-delivery.local.v1.schema.json",
            "nym-issuance-consent-result.local.v1.schema.json",
            "nym-issuance-error.local.v1.schema.json",
            "agora-admission-release.local.v1.schema.json",
            "agora-slice-recovery.local.v1.schema.json",
            "agora-destination-coverage-inspection.local.v1.schema.json",
            "agora-admission-inspection.local.v1.schema.json",
            "agora-admission-material.v1.schema.json",
            "agora-admission-readback.v1.schema.json",
            "agora-admission-receipt.v1.schema.json",
            "agora-admission-request.v1.schema.json",
            "agora-admission-write-result.local.v1.schema.json",
            "whisper-embargo-manifest.v1.schema.json",
            "room-release-audience.v1.schema.json",
            "whisper-embargo-original.v1.schema.json",
            "whisper-embargo-audience-manifest.v1.schema.json",
            "whisper-release-execution.v1.schema.json",
            "whisper-release-intent.v1.schema.json",
            "whisper-source-certificate.v2.schema.json",
            "whisper-source-profile.v2.schema.json",
            "witness-key-delegation.v1.schema.json",
            "witness-signing-request.local.v1.schema.json",
            "witness-signing-result.local.v1.schema.json",
        )
        retired = "agora-publication-receipt.local.v1.schema.json"
        self.assertNotIn(retired, SYNC.SCHEMA_WHITELIST)
        self.assertFalse((SYNC.SCHEMAS_DIR / retired).exists())
        for name in names:
            self.assertIn(name, SYNC.SCHEMA_WHITELIST)
            self.assertNotIn(name, SYNC.MIDDLEWARE_SCHEMA_WHITELIST)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "node"
            for relative in SYNC.NODE_WORKSPACE_SENTINELS:
                sentinel = root / relative
                sentinel.parent.mkdir(parents=True, exist_ok=True)
                sentinel.touch()
            completed = subprocess.run(
                [sys.executable, str(SCRIPT), "--node-src", str(root)],
                text=True, capture_output=True, check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertFalse((root / "protocol/contracts/schemas" / retired).exists())
            for name in names:
                self.assertEqual((root / "protocol/contracts/schemas" / name).read_bytes(),
                                 (SYNC.SCHEMAS_DIR / name).read_bytes())
                self.assertFalse((root / "middleware/schemas" / name).exists())

    def test_maintenance_m0_through_q_mirrors_are_explicit_complete_and_byte_identical(self) -> None:
        groups = (
            (SYNC.SCHEMA_WHITELIST, SYNC.SCHEMAS_DIR, "responsibility-maintenance-*.schema.json", 15),
            (SYNC.EXAMPLE_WHITELIST, SYNC.EXAMPLES_DIR, "*.responsibility-maintenance-*.json", 19),
            (SYNC.INVALID_EXAMPLE_WHITELIST, SYNC.INVALID_EXAMPLES_DIR, "*.responsibility-maintenance-*.json", 27),
        )
        for whitelist, source, pattern, count in groups:
            names = tuple(sorted(path.name for path in source.glob(pattern)))
            self.assertEqual(len(names), count)
            with tempfile.TemporaryDirectory() as temporary:
                target = Path(temporary)
                for name in names:
                    self.assertIn(name, whitelist)
                SYNC.copy_files(names, source, target)
                for name in names:
                    self.assertEqual((target / name).read_bytes(), (source / name).read_bytes())

    def test_local_catalog_contracts_are_reproducible_node_mirrors(self) -> None:
        families = (
            "capability-catalog-request.v1.schema.json",
            "capability-catalog-result.v1.schema.json",
            "capability-catalog-refusal.v1.schema.json",
            "capability-guidance-overlays.local.v1.schema.json",
            "capability-guidance-overlay-inspection.local.v1.schema.json",
            "capability-guidance-overlay-recovery.local.v1.schema.json",
            "capability-guidance.v1.schema.json",
        )
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary)
            for name in families:
                self.assertIn(name, SYNC.SCHEMA_WHITELIST)
            SYNC.copy_files(families, SYNC.SCHEMAS_DIR, target)
            for name in families:
                self.assertEqual((target / name).read_bytes(), (SYNC.SCHEMAS_DIR / name).read_bytes())

    def test_panel_and_lifecycle_contracts_and_examples_are_reproducible_mirrors(self) -> None:
        families = tuple(sorted(
            path.name for path in SYNC.SCHEMAS_DIR.glob("*.schema.json")
            if (path.name.startswith("panel-") and ".local." in path.name)
            or path.name.startswith("participant-restriction-lifecycle")
            or path.name in {
                "responsibility-effect-receipt.v2.schema.json",
                "responsibility-lifecycle-readiness.local.v1.schema.json",
            }
        ))
        self.assertEqual(len(families), 15)
        for whitelist, source, names in (
            (SYNC.SCHEMA_WHITELIST, SYNC.SCHEMAS_DIR, families),
            (SYNC.EXAMPLE_WHITELIST, SYNC.EXAMPLES_DIR, tuple(
                path.name for path in SYNC.EXAMPLES_DIR.glob("*.json")
                if ".panel-" in path.name
            )),
            (SYNC.INVALID_EXAMPLE_WHITELIST, SYNC.INVALID_EXAMPLES_DIR, tuple(
                path.name for path in SYNC.INVALID_EXAMPLES_DIR.glob("*.json")
                if ".panel-" in path.name
            )),
        ):
            with tempfile.TemporaryDirectory() as temporary:
                target = Path(temporary)
                for name in names:
                    self.assertIn(name, whitelist)
                SYNC.copy_files(names, source, target)
                for name in names:
                    self.assertEqual((target / name).read_bytes(), (source / name).read_bytes())

    def test_discovery_contracts_are_synced_to_both_runtime_targets(self) -> None:
        families = (
            "sensorium-device-discovery.request.v1.schema.json",
            "sensorium-device-discovery-candidate.v1.schema.json",
            "sensorium-device-discovery-result.v1.schema.json",
            "deferred-operation-status.v2.schema.json",
        )
        for whitelist in (SYNC.SCHEMA_WHITELIST, SYNC.MIDDLEWARE_SCHEMA_WHITELIST):
            with tempfile.TemporaryDirectory() as temporary:
                target = Path(temporary)
                for family in families:
                    self.assertIn(family, whitelist)
                SYNC.copy_files(families, SYNC.SCHEMAS_DIR, target)
                for family in families:
                    self.assertEqual((target / family).read_bytes(),
                                     (SYNC.SCHEMAS_DIR / family).read_bytes())

    def test_sensorium_os_schema_is_synced_to_its_existing_node_filename(self) -> None:
        canonical = "sensorium-os-error-codes.v1.schema.json"
        self.assertIn(canonical, SYNC.SCHEMA_WHITELIST)
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary)
            SYNC.copy_files(
                (canonical,), SYNC.SCHEMAS_DIR, target, SYNC.NODE_SCHEMA_FILENAMES
            )
            self.assertEqual(
                (target / "sensorium-os-error-codes.v1.json").read_bytes(),
                (SYNC.SCHEMAS_DIR / canonical).read_bytes(),
            )
            self.assertFalse((target / canonical).exists())

    def test_accepts_a_node_workspace_root(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "node"
            for relative in SYNC.NODE_WORKSPACE_SENTINELS:
                target = root / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.touch()

            self.assertEqual(SYNC.resolve_node_root(str(root)), root.resolve())

    def test_rejects_protocol_contracts_as_node_workspace_root(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            contracts = Path(temporary) / "node" / "protocol" / "contracts"
            contracts.mkdir(parents=True)

            with self.assertRaisesRegex(ValueError, "not its protocol/contracts directory"):
                SYNC.resolve_node_root(str(contracts))


class ManualReadbackMirrorTests(unittest.TestCase):
    def test_exact_use_manual_reply_and_named_adapter_have_explicit_mirrors(self):
        names = ("nym-authorship-readback.local.v3", "nym-authorship-readback-response.local.v1")
        script = SCRIPT.with_name("validate-json-schemas.sh")
        setup, _ = script.read_text().split('\necho "Checking JSON syntax..."', 1)
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary)
            for name in names:
                filename = name + ".schema.json"
                self.assertIn(filename, SYNC.SCHEMA_WHITELIST)
                SYNC.copy_files((filename,), SYNC.SCHEMAS_DIR, target)
                self.assertEqual((target / filename).read_bytes(), (SYNC.SCHEMAS_DIR / filename).read_bytes())
                result = subprocess.run(["sh", "-c", setup + '\nschema_for_file "$2"\n', str(script), "--syntax-only", "fixture." + name + ".json"], capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.strip(), str(SYNC.SCHEMAS_DIR / filename))


class MirrorCheckTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "node checkout"
        for relative in SYNC.NODE_WORKSPACE_SENTINELS:
            sentinel = self.root / relative
            sentinel.parent.mkdir(parents=True, exist_ok=True)
            sentinel.touch()

    def run_cli(self, *arguments: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--node-src", str(self.root), *arguments],
            text=True, capture_output=True, check=False,
        )

    def populate(self) -> None:
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)

    def snapshot(self) -> dict:
        # ctime also catches an identical overwrite followed by copy2 restoring
        # the source mtime. atime is excluded: ordinary reads may change it.
        return {
            str(p.relative_to(self.root)): (
                p.stat().st_mode, p.stat().st_mtime_ns, p.stat().st_ctime_ns,
                p.read_bytes() if p.is_file() else None,
            ) for p in [self.root, *self.root.rglob("*")]
        }

    def test_copied_mirrors_pass_check_without_writes(self) -> None:
        self.populate()
        (self.root / "protocol/contracts/unrelated.json").write_text("local extension")
        before = self.snapshot()
        result = self.run_cli("--check")
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        count = len(list(SYNC.mirror_pairs(self.root)))
        self.assertIn(f"{count} checked, 0 failed", result.stdout)
        self.assertEqual(self.snapshot(), before)

    def test_missing_middleware_and_directory_fail_without_repair(self) -> None:
        self.populate()
        missing = self.root / "middleware/schemas/whisper-case-continuation-decision.local.v1.schema.json"
        missing.unlink()
        shutil.rmtree(self.root / "protocol/contracts/golden")
        before = self.snapshot()
        result = self.run_cli("--check")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(f"missing: {missing.relative_to(self.root).as_posix()}", result.stdout)
        self.assertIn("missing: protocol/contracts/golden/", result.stdout)
        self.assertEqual(self.snapshot(), before)

    def test_different_bytes_are_detected_for_every_destination_group(self) -> None:
        self.populate()
        # Cover ordinary, renamed, shared, middleware, Schema Gate and each
        # fixture group; valid JSON with different whitespace still differs.
        targets = [
            self.root / "protocol/contracts/schemas" / SYNC.NODE_SCHEMA_FILENAMES.get(
                SYNC.SCHEMA_WHITELIST[0], SYNC.SCHEMA_WHITELIST[0]),
            self.root / "protocol/contracts/schemas/sensorium-os-error-codes.v1.json",
            self.root / "middleware/schemas" / SYNC.MIDDLEWARE_SCHEMA_WHITELIST[0],
            self.root / "schema-gate/contracts/schemas/agora" / SYNC.SCHEMA_GATE_AGORA_SCHEMA_WHITELIST[0],
            self.root / "protocol/contracts/examples" / SYNC.EXAMPLE_WHITELIST[0],
            self.root / "protocol/contracts/examples/invalid" / SYNC.INVALID_EXAMPLE_WHITELIST[0],
            self.root / "protocol/contracts/examples/semantic-invalid" / SYNC.SEMANTIC_INVALID_EXAMPLE_WHITELIST[0],
            self.root / "protocol/contracts/golden" / SYNC.GOLDEN_WHITELIST[0],
            self.root / "protocol/contracts/vendor-media-types.v1.json",
            next((self.root / "protocol/contracts/schemas/_shared").rglob("*.json")),
        ]
        for target in targets:
            target.write_bytes(target.read_bytes() + b" ")
        before = self.snapshot()
        result = self.run_cli("--check")
        self.assertEqual(result.returncode, 1, result.stderr)
        for target in targets:
            self.assertIn(f"different: {target.relative_to(self.root).as_posix()}", result.stdout)
        self.assertEqual(result.stdout.count("different:"), len(targets))
        self.assertEqual(self.snapshot(), before)

    def test_unreadable_source_or_target_is_not_a_success(self) -> None:
        source = Path(self.temporary.name) / "source.json"
        source.write_text("{}")
        directory = self.root / "a-directory.json"
        directory.mkdir()
        pairs = [(source.with_name("absent.json"), self.root / "target.json"),
                 (source, directory)]
        before = self.snapshot()
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(SYNC.check_mirrors(pairs, self.root), 1)
        self.assertIn("unreadable-source: target.json", output.getvalue())
        self.assertIn("unreadable-target: a-directory.json", output.getvalue())
        self.assertEqual(self.snapshot(), before)

    def test_check_rejects_invalid_root_without_creating_it(self) -> None:
        absent = Path(self.temporary.name) / "absent"
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--check", "--node-src", str(absent)],
            text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("does not name a Node workspace root", result.stderr)
        self.assertFalse(absent.exists())


if __name__ == "__main__":
    unittest.main()
