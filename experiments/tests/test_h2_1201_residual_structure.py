"""Regression tests for the exact 1201 residual-structure replay."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import h2_1201_residual_structure as residual


class TestResidualStructure(unittest.TestCase):
    def test_exact_replay(self):
        result = residual.replay()
        self.assertEqual(result["targets"]["32"]["bits"], 321)
        self.assertEqual(result["targets"]["47"]["bits"], 471)
        self.assertEqual(
            result["targets"]["32"]["mersenne_candidates_checked"], 161
        )
        self.assertEqual(
            result["targets"]["47"]["mersenne_exponents"],
            [1, 47, 93, 139, 185, 231, 277, 323, 369, 415, 461],
        )
        self.assertTrue(result["targets"]["32"]["all_mersenne_gcds_one"])
        self.assertTrue(result["targets"]["47"]["all_mersenne_gcds_one"])
        self.assertEqual(
            result["targets"]["32"]["supported_successor_candidates_checked"],
            5156,
        )
        self.assertEqual(
            result["targets"]["47"]["supported_successor_candidates_checked"],
            11035,
        )
        self.assertTrue(
            result["targets"]["32"]["all_supported_successor_gcds_one"]
        )
        self.assertTrue(
            result["targets"]["47"]["all_supported_successor_gcds_one"]
        )


if __name__ == "__main__":
    unittest.main()
