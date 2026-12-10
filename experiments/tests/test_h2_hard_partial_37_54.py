"""Tests for the higher-exponent independent collision certificates."""

from __future__ import annotations

import copy
import json
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import h2_hard_partial_37_54 as hard


class TestHigherHardPairCertificates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "reports" / "h2_hard_partial_37_54_certificates.json"
        cls.records = json.loads(path.read_text())

    def test_all_41_pairs_have_strict_certificates(self):
        statuses = Counter(hard.verify_certificate(record) for record in self.records)
        self.assertEqual(statuses, {"EXCLUDED": 40, "UNRESOLVED": 1})
        unresolved = [(record["z"], record["e"]) for record in self.records
                      if record["status"] == "UNRESOLVED"]
        self.assertEqual(unresolved, [(1201, 47)])

    def test_tampered_successor_product_is_rejected(self):
        record = copy.deepcopy(self.records[0])
        record["steps"][0]["factors"][0]["exponent"] += 1
        with self.assertRaisesRegex(ValueError, "successor factor product mismatch"):
            hard.verify_certificate(record)


if __name__ == "__main__":
    unittest.main()
