"""Replay the finite arithmetic used in the pointwise semiprime shape bounds."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


def verify_small_layers(factor_counts, certify_prime, binary_group):
    factors = {
        2**4 + 1: {17: 1},
        2**8 + 1: {257: 1},
        2**16 + 1: {65537: 1},
        2**32 + 1: {641: 1, 6700417: 1},
        18: {2: 1, 3: 2},
        258: {2: 1, 3: 1, 43: 1},
        3277: {29: 1, 113: 1},
        44: {2: 2, 11: 1},
        12: {2: 2, 3: 1},
        65538: {2: 1, 3: 2, 11: 1, 331: 1},
        642: {2: 1, 3: 1, 107: 1},
        108: {2: 2, 3: 3},
        274178: {2: 1, 137089: 1},
        137090: {2: 1, 5: 1, 13709: 1},
        13710: {2: 1, 3: 1, 5: 1, 457: 1},
    }
    for value, expected in factors.items():
        assert factor_counts(value) == expected, value

    large_root = 67280421310721
    certify_prime(large_root)
    assert factor_counts(274177) == {274177: 1}
    assert large_root * 274177 == 2**64 + 1
    assert (large_root + 1) % 9 == 0

    # At a=18 the k=2, m=9 exception has only one compatible transfer.
    assert (2**18 + 1) // (2**6 + 1) == 4033 == 37 * 109
    assert factor_counts(4033) == {37: 1, 109: 1}
    assert factor_counts(38) == {2: 1, 19: 1}
    assert factor_counts(20) == {2: 2, 5: 1}
    assert factor_counts(110) == {2: 1, 5: 1, 11: 1}
    assert Fraction(19 * 109, 2048) < Fraction(8, 5)
    assert binary_group(18, 4033, set()) == {3, 5, 7, 13}


def verify_split_inequalities(verify_gap):
    assert Fraction(64, 41) > Fraction(5, 4)
    assert Fraction(25, 16) > Fraction(5, 4)
    assert Fraction(7, 8) > Fraction(16, 21)
    assert Fraction(5, 4) / Fraction(145, 128) > Fraction(65, 64)
    assert Fraction(1, 13) > Fraction(1, 16)
    assert Fraction(9, 91) < Fraction(1, 8)
    assert Fraction(91, 72) > Fraction(65, 64)
    lower, upper = Fraction(1245, 1000), Fraction(1252, 1000)
    assert lower < Fraction(5, 4) / (1 + Fraction(1, 256) + Fraction(1, 2 * 256**2))
    assert Fraction(5, 4) < upper
    verify_gap(lower, upper, omit_three=True)


def verify_high_three_mantissas(primes_below, mantissa, factor_counts, verify_gap):
    pure_cap = Fraction(1319, 1000)
    verify_gap(pure_cap, Fraction(2), omit_three=True)
    threshold = Fraction(8, 5)
    assert Fraction(6, 5) * pure_cap * Fraction(97, 96) < threshold / (1 + Fraction(1, 2**14))
    for q in primes_below(97):
        target = mantissa(Fraction(3 * q))
        if q != 5 and target >= threshold:
            assert Fraction(6, 5) * pure_cap * Fraction(q, q - 1) < target / (1 + Fraction(1, 64))
    assert factor_counts(2**6 + 1) == {5: 1, 13: 1}
    assert factor_counts(2**10 + 1) == {5: 2, 41: 1}
    print("At k=2, no semiprime transfer 3*q has mantissa at least 8/5.")


def main():
    directory = Path(__file__).parent
    known = run_path(str(directory / "erdos1052-prime-transfer-exact.py"))
    prime_gaps = run_path(str(directory / "erdos1052-one-return-layer-gaps.py"))
    binary = run_path(str(directory / "erdos1052-small-binary-transfer.py"))
    verify_small_layers(binary["factor_counts"], known["certify_prime"], binary["binary_group"])
    verify_gap = run_path(str(directory / "erdos1052-pure-prime-layer-gap.py"))["verify_gap"]
    verify_split_inequalities(verify_gap)
    verify_high_three_mantissas(prime_gaps["primes_below"], prime_gaps["mantissa"],
                                binary["factor_counts"], verify_gap)
    print("Checked the initial Fermat chains and the exceptional binary closure at a=18.")


if __name__ == "__main__":
    main()
