"""Certify one-return gaps for prime-index and growing Fermat branches.

The search is deliberately conservative: ``could_be_prime`` may retain
pseudoprimes, so an exhausted search is still a valid certificate.
"""

from argparse import ArgumentParser
from fractions import Fraction
from math import isqrt
from pathlib import Path
from runpy import run_path


PRIME_LIMIT = 5_000
RADIUS_BITS = 32
RADIUS = Fraction(1, 1 << RADIUS_BITS)
FERMAT_EXPONENT_BOUND = 3 * (1 << 30)
EXPECTED_PRIMES = 668
EXPECTED_LAYER_COUNTS = {1: 485, 2: 501}
EXPECTED_AUTOMATIC_FERMAT = 298
EXPECTED_FERMAT_GAPS = 369
EXPECTED_COMPLETE = 365


def primes_below(cutoff):
    sieve = bytearray(b"\x01") * cutoff
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(cutoff - 1) + 1):
        if sieve[p]:
            sieve[p * p:cutoff:p] = bytes((cutoff - 1 - p * p) // p + 1)
    return [p for p in range(3, cutoff, 2) if sieve[p]]


def mantissa(value):
    while value >= 2:
        value /= 2
    while value < 1:
        value *= 2
    return value


def layer_limit(q, k):
    transfer = Fraction(q, 1 << (q.bit_length() - 1))
    raw = transfer * Fraction((1 << k) + 1, 1 << k)
    assert raw != 2
    # The finite-layer value approaches raw from below.  If raw is above
    # the dyadic boundary, the certified radius must not cross it.
    if raw > 2:
        assert raw - 2 > RADIUS
    return mantissa(raw)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="list all completely screened primes")
    args = parser.parse_args()

    repo = Path(__file__).parent
    ternary = run_path(str(repo / "erdos1052-semiprime-three-intervals.py"))
    pure = run_path(str(repo / "erdos1052-pure-forest-gap.py"))
    primes = primes_below(PRIME_LIMIT)
    assert len(primes) == EXPECTED_PRIMES

    layer_good = {}
    layer_states = 0
    for k in (1, 2):
        good = set()
        for q in primes:
            center = layer_limit(q, k)
            try:
                states, _ = ternary["verify_gap"](
                    center - RADIUS, center + RADIUS,
                    pure["next_vertices"], pure["could_be_prime"], base=q,
                )
            except AssertionError:
                continue
            layer_states += states
            good.add(q)
        assert len(good) == EXPECTED_LAYER_COUNTS[k]
        layer_good[k] = good

    automatic_fermat = set()
    fermat_good = set()
    fermat_states = 0
    for q in primes:
        transfer = Fraction(q, 1 << (q.bit_length() - 1))
        if transfer <= Fraction(4, 3):
            # A simple 3 alone has abundance 4/3, already above the whole
            # binary forest abundance.
            automatic_fermat.add(q)
            continue
        center = Fraction(3, 4) * transfer
        assert center - 1 > RADIUS  # no wrap after the two removals
        try:
            states, _ = ternary["verify_gap"](
                center - RADIUS, center + RADIUS,
                pure["next_vertices"], pure["could_be_prime"],
                base=q, omit_three=True,
            )
        except AssertionError:
            continue
        fermat_states += states
        fermat_good.add(q)

    assert len(automatic_fermat) == EXPECTED_AUTOMATIC_FERMAT
    assert len(fermat_good) == EXPECTED_FERMAT_GAPS
    assert set(primes) - automatic_fermat - fermat_good == {3499}

    complete = layer_good[1] & layer_good[2] & (automatic_fermat | fermat_good)
    assert len(complete) == EXPECTED_COMPLETE
    assert 3 in complete
    applicable = sorted(complete - {3})
    assert len(applicable) == EXPECTED_COMPLETE - 1

    # For k*ell >= 34 the exact layer abundance is within 2^-33 of
    # its limit, hence inside a certified radius-2^-32 gap.
    assert 2 * Fraction(1, 1 << 34) < RADIUS
    # In the Fermat branch p_3 >= 4a+1.  Splitting the error allowance
    # equally proves that a >= 3*2^30 lies inside the certified gap.
    a = FERMAT_EXPONENT_BOUND
    assert Fraction(3, 2) / (4 * a + 1) < RADIUS / 2
    assert a >= 34
    assert Fraction(3, 2) * Fraction(1, 1 << 34) < RADIUS / 2
    assert a > (PRIME_LIMIT - 1) // 2  # q cannot then be a direct seed factor

    print(f"Primes screened: {len(primes)} (q < {PRIME_LIMIT})")
    print(f"Prime-index gaps: k=1 {len(layer_good[1])}, k=2 {len(layer_good[2])}")
    print(f"Fermat branch: {len(automatic_fermat)} automatic, {len(fermat_good)} gaps, exception 3499")
    print(f"Complete fixed-prime classes (excluding q=3): {len(applicable)}")
    print(f"States: layer {layer_states:,}, Fermat {fermat_states:,}")
    print(f"Bounds: ell <= 31 (k=1), ell <= 13 (k=2), a < {FERMAT_EXPONENT_BOUND}")
    if args.list:
        print("Complete primes:")
        print(", ".join(map(str, applicable)))


if __name__ == "__main__":
    main()
