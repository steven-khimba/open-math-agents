"""Verify exact numerical bounds for the even 3^19 cyclotomic layers."""

from fractions import Fraction
import json
from pathlib import Path
from runpy import run_path

from sympy import primerange

from h2_3e19_forced_terminal import FIXED_SIMPLE
from h2_3e19_terminal17_phase2_ladder import PATHS, verify as verify_ladder
from h2_fermat_partial_collisions import verify


TARGET = Fraction(3**14, 2**22)
PHASE_TWO_TARGET = TARGET / Fraction(18, 17)


def possible_payments(lower, upper, cap):
    payments = {}
    for charge in range(cap + 1):
        scale = Fraction(3**charge)
        while scale > upper:
            scale /= 2
        while scale * 2 <= upper:
            scale *= 2
        values = []
        while scale >= lower:
            values.append(scale)
            scale /= 2
        if values:
            payments[charge] = values
    return payments


def phase_two_prime_gap():
    repo = Path(__file__).resolve().parent.parent
    records = {}
    for suffix in ("divisor_progressions", "divisor_extensions", "divisor_extensions2",
                   "phase2_factor_collisions", "47progressions"):
        ledger = repo / f"experiments/reports/h2_3e19_{suffix}.json"
        records.update((row["odd_divisor"], row) for row in json.loads(ledger.read_text())
                       if row["e"] == 19 and row["phase"] == 2)
    verify_ladder()
    for prime in primerange(3, 353):
        if prime not in PATHS:
            verify(records[prime])
    # Each surviving odd prime index is at least 353. The abundance
    # with five copies is (4131/4096)/(1+16^-index), strictly below
    # its centre and within 2^-128 of it.
    center = Fraction(4131, 4096)
    radius = Fraction(1, 2**128)
    assert center * Fraction(1, 16**353) < radius
    notes = repo / "research/erdos1052"
    pure = run_path(str(notes / "erdos1052-pure-forest-gap.py"))
    verify_gap = run_path(str(notes / "erdos1052-semiprime-three-intervals.py"))["verify_gap"]
    omitted = FIXED_SIMPLE | {17}

    def uncharged(roots, cutoff, horizon):
        return (row for row in pure["next_vertices"](roots, cutoff, horizon)
                if row[0] not in omitted)

    def could_be_prime(candidate):
        return candidate not in omitted and pure["could_be_prime"](candidate)

    assert verify_gap(center - radius, center, uncharged, could_be_prime, budget=5) == (
        2662, 428888961391,
    )
    print("Dyadic part 4: the five-copy prime-index interval closes in 2,662 states.")


def main():
    # At dyadic part k >= 8, the sum of all possible absolute
    # cyclotomic corrections is at most 2^-8/(1-2^-16) < 1/255.
    error = Fraction(1, 255)
    assert Fraction(1, 2**8) / (1 - Fraction(1, 2**16)) < error
    lo, hi = 1 - error, 1 / (1 - error)
    payments = possible_payments(lo, TARGET * hi, 14)
    assert payments == {
        0: [1], 2: [Fraction(9, 8)], 7: [Fraction(2187, 2048)],
        12: [Fraction(3**12, 2**19)], 14: [TARGET],
    }
    assert (Fraction(9, 8) / hi)**2 > TARGET
    assert Fraction(2187, 2048) / lo < Fraction(18, 17) * Fraction(68, 67)
    assert Fraction(3**12, 2**19) / lo < Fraction(18, 17)
    # The 17 path starts 17 -> upwards to a prime at least 67.
    # Other paths start at Mersenne primes of odd exponent >= 7.
    pure_tail_excess = Fraction(8, 3 * (2**7 - 2))
    with_terminal_17 = Fraction(18, 17) * Fraction(68, 66) / (1 - pure_tail_excess)
    assert with_terminal_17 < Fraction(9, 8) / hi
    print("Dyadic part at least 8: all 14 copies belong to the initial layer.")

    # At k=4 the initial layer is exactly the terminal 17.
    remainder = PHASE_TWO_TARGET
    small_correction = Fraction(1, 16**3)
    first = possible_payments(
        Fraction(16, 17), remainder * Fraction(16, 17) * (1 + small_correction), 12,
    )
    higher = possible_payments(1 / (1 + small_correction), remainder, 12)
    assert set(first) == {0, 5, 12}
    assert set(higher) == {0, 7, 12}
    print("Dyadic part 4: a prime-index layer pays 5 or 12 if charged.")
    print("A higher prime-power layer pays 7 or 12 if charged.")
    phase_two_prime_gap()


if __name__ == "__main__":
    main()
