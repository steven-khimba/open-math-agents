"""Regression test for the two definitive z=1201 exclusions."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import h2_binary_three_collision as collision


class TestBinaryThreeCollision(unittest.TestCase):
    def test_both_1201_pairs_are_instantiated(self):
        result = collision.replay()
        self.assertEqual(result["z_mod_3"], 1)
        self.assertEqual([row["e"] for row in result["pairs"]], [32, 47])
        self.assertTrue(
            all(
                row["status"] == "EXCLUDED_BY_BINARY_THREE_COLLISION"
                for row in result["pairs"]
            )
        )


if __name__ == "__main__":
    unittest.main()
