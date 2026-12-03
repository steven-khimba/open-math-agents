"""Upper envelopes for neutral minus-phase marker packets at scale 2^k."""

from fractions import Fraction as F
from functools import cache
from math import lcm
from sys import argv

SHIFTS = (3, 5, 7, 11, 13, 17, 19, 31, 37)
EXPONENTS = (3, 5, 7, 11)
CAP_OFFSET = 13


def order2(p):
    for order in range(1, p):
        if pow(2, order, p) == 1:
            return order
    raise AssertionError(p)


def upper_for_residue(k):
    def possible(offset, error):
        return (
            all((pow(2, k + offset, p) - error) % p for p in SHIFTS)
            and (pow(2, k + offset, 5) - error) % 5 != 4
        )

    @cache
    def path(offset, error):
        # The first odd shift whose successor is at or above the cap.
        shift = CAP_OFFSET - offset
        shift += (shift + 1) % 2
        tail = F(2, 2**(offset + shift))
        for b in range(1, CAP_OFFSET - offset, 2):
            new_offset = offset + b
            new_error = 2**b * error + 1
            if possible(new_offset, new_error):
                tail = max(tail, path(new_offset, new_error))
        return F(1, 2**offset) + tail

    # Leaves starting at the cap or above have odd exponents; attach
    # their entire paths using the unrestricted telescoping bound.
    large_leaves = F(8, 3 * 2**CAP_OFFSET)
    return large_leaves + sum(path(offset, 1) for offset in range(1, CAP_OFFSET, 2)
                              if possible(offset, 1) and all((k + offset) % p for p in EXPONENTS))


def main():
    period = lcm(*(order2(p) for p in SHIFTS), *EXPONENTS)
    assert period == 27720
    caps = {k: upper_for_residue(k) for k in range(0, period, 4)}
    excluded = {k: value for k, value in caps.items() if value < 1}
    assert len(excluded) == 6105
    assert max(excluded.values()) == F(12271, 12288)
    X0 = 8192
    assert max(excluded.values()) * F(X0, X0 - 3) + F(3, 2 * (X0 - 1)) < 1 - F(2, X0)
    print("modulus", period, "tested", len(caps), "excluded", len(excluded),
          "max excluded coefficient", max(excluded.values()), "base cutoff", X0)
    if len(argv) > 1:
        assert argv[1] == "residues"
        print(*(k for k in caps if k not in excluded))


if __name__ == "__main__":
    main()
