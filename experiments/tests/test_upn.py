"""Tests for the exact unitary-perfect arithmetic core."""

from __future__ import annotations

import sys
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import upn


class TestFactorization(unittest.TestCase):
    def test_factorization(self):
        self.assertEqual(upn.factorization(1), {})
        self.assertEqual(upn.factorization(6), {2: 1, 3: 1})
        self.assertEqual(upn.factorization(90), {2: 1, 3: 2, 5: 1})
        self.assertEqual(
            upn.factorization(87360),
            {2: 6, 3: 1, 5: 1, 7: 1, 13: 1},
        )

    def test_factorization_rejects_zero(self):
        with self.assertRaises(ValueError):
            upn.factorization(0)


class TestKnownSolutions(unittest.TestCase):
    def test_five_known_upns(self):
        self.assertEqual(len(upn.KNOWN_UPNS), 5)
        for n in upn.KNOWN_UPNS:
            with self.subTest(n=n):
                self.assertTrue(upn.is_unitary_perfect(n))
                self.assertEqual(upn.unitary_sigma(n), 2 * n)
                self.assertEqual(upn.abundance(n), 2)

    def test_binary_exponents(self):
        self.assertEqual(
            [upn.binary_exponent(n) for n in upn.KNOWN_UPNS],
            [1, 2, 1, 6, 18],
        )

    def test_wall_fifth_components(self):
        n = upn.KNOWN_UPNS[-1]
        comps = dict(upn.prime_power_components(n))
        self.assertEqual(comps[2], 18)
        self.assertEqual(comps[5], 4)
        self.assertEqual(comps[313], 1)
        self.assertEqual(len(comps), 12)

    def test_no_small_odd_upn(self):
        # The known theorem says there are no odd unitary perfect numbers.
        # This only checks the finite range, as a regression test.
        for n in range(1, 2000, 2):
            self.assertFalse(upn.is_unitary_perfect(n), n)


class TestArithmetic(unittest.TestCase):
    def test_unitary_sigma_6_and_90(self):
        self.assertEqual(upn.unitary_sigma(6), 12)
        self.assertEqual(upn.unitary_sigma(90), 180)
        self.assertEqual(upn.unitary_sigma(87360), 174720)

    def test_multiplicativity_on_coprime_factors(self):
        for a, b in [(6, 5), (9, 10), (25, 13), (3, 8)]:
            self.assertEqual(
                upn.unitary_sigma(a * b),
                upn.unitary_sigma(a) * upn.unitary_sigma(b),
            )

    def test_abundance_fraction(self):
        self.assertEqual(upn.abundance(6), Fraction(2, 1))
        self.assertEqual(upn.abundance(3), Fraction(4, 3))
        self.assertEqual(upn.abundance(9), Fraction(10, 9))

    def test_successor_odd_factors(self):
        self.assertEqual(upn.successor_odd_factors((3, 2)), {5: 1})
        self.assertEqual(upn.successor_odd_factors((5, 1)), {3: 1})
        self.assertEqual(upn.successor_odd_factors((3, 3)), {7: 1})
        self.assertEqual(upn.successor_odd_factors((7, 2)), {5: 2})

    def test_dyadic_cost(self):
        self.assertEqual(upn.dyadic_cost((3, 1)), 2)  # 4
        self.assertEqual(upn.dyadic_cost((3, 2)), 1)  # 10
        self.assertEqual(upn.dyadic_cost((5, 1)), 1)  # 6
        self.assertEqual(upn.dyadic_cost((5, 4)), 1)  # 626

    def test_odd_part(self):
        self.assertEqual(upn.odd_part(6), 3)
        self.assertEqual(upn.odd_part(64), 1)
        self.assertEqual(upn.odd_part(87360), 1365)

    def test_valuation(self):
        self.assertEqual(upn.valuation(90, 3), 2)
        self.assertEqual(upn.valuation(90, 2), 1)
        self.assertEqual(upn.valuation(90, 7), 0)
        self.assertEqual(upn.valuation_vector(90, [2, 3, 5, 7]), {2: 1, 3: 2, 5: 1, 7: 0})

    def test_reconstruct(self):
        self.assertEqual(upn.reconstruct([(2, 1), (3, 2), (5, 1)]), 90)


class TestCertificate(unittest.TestCase):
    def test_check_six(self):
        cert = upn.check(6)
        self.assertTrue(cert["ok"])
        self.assertEqual(cert["binary_exponent"], 1)
        self.assertEqual(cert["odd_component_count"], 1)
        self.assertEqual(cert["sigma_star"], 12)
        self.assertEqual(cert["abundance"], "2")

    def test_check_non_solution(self):
        cert = upn.check(12)
        self.assertFalse(cert["ok"])


if __name__ == "__main__":
    unittest.main()
