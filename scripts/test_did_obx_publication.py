"""Verify the file fingerprints printed in the local P108 publication package."""

from hashlib import sha256
from pathlib import Path
import re
import unittest

PROPOSALS = Path(__file__).resolve().parents[1] / "doc/project/40-proposals"
METHOD = PROPOSALS / "108-did-obx-method"


class PublicationTests(unittest.TestCase):
    def test_fingerprints_match_the_versioned_context_and_vector_bytes(self):
        text = METHOD.with_suffix(".md").read_text(encoding="utf-8")
        for heading, filename in (
            ("6.4 JSON-LD context", "did-obx-v1.jsonld"),
            ("10. Test vectors", "vectors-v1.json"),
        ):
            with self.subTest(filename=filename):
                section = re.split(r"^#{1,6} ", text.split(heading + "\n", 1)[1], maxsplit=1, flags=re.M)[0]
                fingerprint = re.search(r"SHA-256[\s\S]*?`([0-9a-f]{64})`", section)
                self.assertIsNotNone(fingerprint)
                self.assertEqual(fingerprint[1], sha256((METHOD / filename).read_bytes()).hexdigest())
