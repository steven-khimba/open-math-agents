"""Regression tests for resumable H2 cascade certificates."""

from __future__ import annotations

import copy
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import h2_gp_cascade as h2


class TestH2Certificates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.control = h2.resolve_one((3, 19, 30))

    def test_3_19_complete_survivor(self):
        self.assertEqual(self.control["status"], "SURVIVOR")
        self.assertEqual(h2.validate_certificate_record(self.control), "SURVIVOR")
        self.assertEqual(
            (int(self.control["K_num"]), int(self.control["K_den"])),
            (8388608, 4782969),
        )

    def test_tampered_demand_witness_is_rejected(self):
        record = copy.deepcopy(self.control)
        record["bad"] = {"5": 2}
        with self.assertRaisesRegex(ValueError, "bad-demand witness mismatch"):
            h2.validate_certificate_record(record)

    def test_incomplete_failure_must_be_reachable(self):
        record = copy.deepcopy(self.control)
        record["status"] = "INCOMPLETE"
        record["failed_n"] = "17"
        with self.assertRaisesRegex(ValueError, "failed_n is not reachable"):
            h2.validate_certificate_record(record)

    def test_restart_skips_a_valid_certified_pair(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "ledger.json"
            h2.atomic_write_json(path, [self.control])
            before = json.loads(path.read_text())
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                h2.run_resolve([(3, 19)], 30, path)
            self.assertIn("resuming 1 certified pairs; running 0", output.getvalue())
            self.assertEqual(json.loads(path.read_text()), before)


class TestH2PartialLedgers(unittest.TestCase):
    def test_saved_partial_ranges_are_structurally_valid(self):
        reports = Path(__file__).resolve().parents[1] / "reports"
        self.assertEqual(
            h2.validate_partial_ledger(reports / "h2_partial_19_36.json", 19, 36),
            18,
        )
        self.assertEqual(
            h2.validate_partial_ledger(reports / "h2_partial_37_54.json", 37, 54),
            18,
        )


if __name__ == "__main__":
    unittest.main()
