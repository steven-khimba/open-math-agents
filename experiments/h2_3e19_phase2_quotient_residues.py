"""Verify residue classes in which a prime phase-two quotient is impossible."""

import argparse
from fractions import Fraction
from math import gcd, lcm, prod

from sympy import isprime, primerange

from h2_3e19_forced_terminal import FIXED_SIMPLE


# Period, residue of the odd prime index, and a path from the quotient's
# forced child to an occupied simple prime.
GROUPS = (
    ((5, 3, (11,)),),
    ((9, 4, (73, 37, 19, 5)), (33, 28, (67, 17))),
    ((17, 2, (137, 23)), (34, 33, (17,))),
    ((29, 18, (59, 5)),),
    ((41, 26, (83, 7)),),
    ((83, 55, (499, 5)),),
    ((89, 32, (179, 5)),),
    ((101, 61, (809, 5)),),
    ((107, 61, (643, 7)),),
    ((113, 108, (227, 19, 5)),),
    ((173, 33, (347, 29, 5)),),
    ((193, 133, (6563, 547, 137, 23)),),
    ((233, 167, (467, 13)),),
    ((239, 14, (5737, 19, 5)),),
    ((293, 166, (587, 7)),),
    ((367, 302, (2203, 19, 5)),),
    ((401, 246, (3209, 5)),),
    ((449, 167, (3593, 599, 5)),),
    ((491, 415, (3929, 5)),),
    ((509, 112, (4073, 7)), (509, 352, (1019, 5))),
)


def verify_path(period, residue, path):
    child = path[0]
    modulus = 17**2 if child == 17 else child
    assert gcd(period, residue) == 1
    assert pow(16, period, modulus) == 1
    assert (pow(16, residue, modulus) + 18) % modulus == 0
    occupied = FIXED_SIMPLE | {17}
    assert all(isprime(p) for p in path)
    assert not set(path[:-1]) & occupied
    assert path[-1] in occupied
    for parent, descendant in zip(path, path[1:]):
        assert descendant < parent and (parent + 1) % descendant == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index-range", nargs=2, type=int, metavar=("START", "STOP"),
                        help="also screen the exact quotient at prime indices in [START, STOP)")
    args = parser.parse_args()
    remaining = Fraction(1)
    combined_period = 1
    for group in GROUPS:
        for rule in group:
            verify_path(*rule)
        period = lcm(*(modulus for modulus, _, _ in group))
        assert gcd(combined_period, period) == 1
        combined_period *= period
        units = [a for a in range(period) if gcd(a, period) == 1]
        kept = sum(not any(a % modulus == b for modulus, b, _ in group) for a in units)
        remaining *= Fraction(kept, len(units))
    expected = 1 - prod((
        Fraction(3, 4), Fraction(4, 5), Fraction(7, 8),
        Fraction(27, 28), Fraction(39, 40), Fraction(81, 82),
        Fraction(87, 88), Fraction(99, 100), Fraction(105, 106),
        Fraction(111, 112), Fraction(171, 172), Fraction(191, 192),
        Fraction(231, 232), Fraction(237, 238), Fraction(291, 292),
        Fraction(365, 366), Fraction(399, 400), Fraction(447, 448),
        Fraction(489, 490), Fraction(253, 254),
    ))
    assert 1 - remaining == expected
    assert any(353 % modulus == residue for group in GROUPS for modulus, residue, _ in group)
    print(f"Verified {sum(map(len, GROUPS))} classes, covering {1 - remaining} "
          "of reduced residues "
          f"modulo {combined_period}.")
    print("Index 353 falls in an excluded prime-quotient class.")
    if args.index_range:
        start, stop = args.index_range
        if not 353 <= start < stop:
            parser.error("require 353 <= START < STOP")
        count = 0
        undecided = []
        for index in primerange(start, stop):
            quotient, remainder = divmod((1 << (4 * index)) + 1, 17)
            assert remainder == 0 and quotient > 3
            if pow(3, quotient - 1, quotient) == 1:
                undecided.append(index)
            else:
                count += 1
        print(f"Base 3 certifies {count} composite quotients in [{start}, {stop}).")
        print(f"Prime indices left undecided by this test: {undecided}")


if __name__ == "__main__":
    main()
