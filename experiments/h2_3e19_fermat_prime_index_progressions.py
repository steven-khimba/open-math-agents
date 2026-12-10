"""Certify Fermat-prime phase-index progressions excluded for 3^19.

If the binary phase is T and F_T = 2^(2^T)+1 is prime, its simple row
supplies the odd part 2^(2^T-1)+1.  An odd-divisor collision certificate at
index d therefore applies whenever ord_d(2) divides T.
"""

from fractions import Fraction
from math import gcd
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))

from h2_fermat_partial_collisions import verify  # noqa: E402


LEDGER = ROOT / "experiments/reports/h2_3e19_divisor_progressions.json"

# These are the divisibility-minimal orders arising from every phase-zero
# entry in the existing odd-divisor ledger.  A pair (s, d) means ord_d(2)=s.
MINIMAL_ORDER_WITNESSES = {
    3: 7,
    4: 5,
    5: 31,
    7: 127,
    11: 23,
    23: 47,
    58: 59,
    82: 83,
    83: 167,
    106: 107,
}


def order_two(modulus):
    """Return the multiplicative order of 2 by exhaustive exact arithmetic."""
    assert modulus > 1 and gcd(2, modulus) == 1
    value = 1
    for exponent in range(1, modulus + 1):
        value = value * 2 % modulus
        if value == 1:
            return exponent
    raise AssertionError("Euler's theorem failed")


def lcm(left, right):
    return left // gcd(left, right) * right


def union_density(moduli):
    """Exact density of integers divisible by at least one listed modulus."""
    total = Fraction(0)
    for mask in range(1, 1 << len(moduli)):
        common = 1
        parity = 0
        for index, modulus in enumerate(moduli):
            if mask & (1 << index):
                common = lcm(common, modulus)
                parity += 1
        total += Fraction(1 if parity % 2 else -1, common)
    return total


def verify_progressions():
    records = json.loads(LEDGER.read_text())
    phase_zero = {
        record["odd_divisor"]: record
        for record in records
        if record["phase"] == 0
    }
    assert len(phase_zero) == 43

    # Derive the complete divisibility-minimal order set from the ledger,
    # rather than merely checking the ten advertised examples.
    order_pairs = {
        divisor: order_two(divisor)
        for divisor in phase_zero
    }
    orders = sorted(set(order_pairs.values()))
    minimal = tuple(
        order
        for order in orders
        if not any(order % smaller == 0 for smaller in orders if smaller < order)
    )
    assert minimal == tuple(MINIMAL_ORDER_WITNESSES)

    for order, divisor in MINIMAL_ORDER_WITNESSES.items():
        assert order_pairs[divisor] == order
        record = phase_zero[divisor]
        verify(record)

        # Every saved seed is an independently checked prime divisor of
        # 2^d+1.  If order | T, then d | 2^T-1; the quotient is odd, so
        # 2^d+1 divides 2^(2^T-1)+1.
        assert divisor % 2 == 1
        assert all(pow(2, divisor, seed) == seed - 1 for seed in record["seeds"])
        assert pow(2, order, divisor) == 1
        assert all(pow(2, exponent, divisor) != 1 for exponent in range(1, order))
        fermat_successor_index = 2**order - 1
        auxiliary_seed = 2**divisor + 1
        assert fermat_successor_index % divisor == 0
        assert (fermat_successor_index // divisor) % 2 == 1
        assert pow(2, fermat_successor_index, auxiliary_seed) == auxiliary_seed - 1

    density = union_density(tuple(MINIMAL_ORDER_WITNESSES))
    assert density == Fraction(14642163, 20538931)
    assert density > Fraction(7128, 10000)

    print(f"Replayed {len(MINIMAL_ORDER_WITNESSES)} minimal index progressions.")
    print(f"Excluded phase-index multiples: {tuple(MINIMAL_ORDER_WITNESSES)}.")
    print(f"Conditional natural density: {density} = {float(density):.9f}.")
    print("Scope: candidates with repeated part 3^19 and prime F_T, T >= 1.")


if __name__ == "__main__":
    verify_progressions()
