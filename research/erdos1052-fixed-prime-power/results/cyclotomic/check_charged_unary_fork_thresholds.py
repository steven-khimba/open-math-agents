"""Verify fork thresholds from the e11 and e19 charged-unary gap certificates."""

from fractions import Fraction

from check_e11_fork_threshold import CHARGE_CAP, neutral_starts, reciprocal_mass
from check_e19_fork_threshold import check_threshold


def check_e11_threshold(leaf_bits, supplier_bits, gap_bits, upper):
    delta = Fraction(1, 2**gap_bits)
    target = Fraction(6561, 4096)
    minimum_loss = (Fraction(6, 5) * delta - Fraction(1, 2**94)) / target
    assert minimum_loss > Fraction(74, 100) * delta

    leaf_limit, supplier_limit = 2**leaf_bits, 2**supplier_bits
    neutral_count = len(neutral_starts(1)) - len(neutral_starts(leaf_limit))
    low_coefficient = max(
        2 * ((neutral_count + charged) // 2) + Fraction(3, 2) * (CHARGE_CAP - charged)
        for charged in range(2, CHARGE_CAP + 1)
    )
    high = reciprocal_mass(leaf_limit)
    omitted_bound = high / 4 + high**2 + low_coefficient / (supplier_limit - 1)
    assert omitted_bound < upper * delta < minimum_loss

    print(f"Leaf labels at most 2^{leaf_bits}; supplier label at most 2^{supplier_bits}")
    print(f"Omitted log gain < ({upper}) * 2^-{gap_bits}")
    print(f"Required log gain > (74/100) * 2^-{gap_bits}")


if __name__ == "__main__":
    print("e11, at most one retained charged edge")
    check_e11_threshold(67, 72, 67, Fraction(54, 100))
    print("e19 without leaf 47, at most two retained charged edges")
    check_threshold(62, 68, 63, 5, 3, Fraction(73, 100))
