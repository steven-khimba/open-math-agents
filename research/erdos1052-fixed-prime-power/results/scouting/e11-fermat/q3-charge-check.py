#!/usr/bin/env python3
"""Exact rational and forced-core replay for the q=3 charge bounds."""

from fractions import Fraction as Q
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def tail(first_vertex):
    return 1 + Q(2, first_vertex - 1)


def factor(n):
    out = []
    d = 2
    while d <= isqrt(n):
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def core(e):
    candidates = [p for p in factor(3**e + 1) if p != 2]
    seen = set()
    charge = 0
    while candidates:
        p = candidates.pop()
        assert p != 3 and p not in seen and prime(p)
        seen.add(p)
        for d in factor(p + 1):
            if d == 3:
                charge += 1
            elif d != 2:
                candidates.append(d)
    return tuple(sorted(seen)), charge


def partitions(total, least=1):
    if total == 0:
        yield ()
    for first in range(least, total + 1):
        for remainder in partitions(total - first, first):
            yield (first, *remainder)


def labels_for_e11():
    """Use the sum of Fermat and other packets' dyadic exponents."""
    forest, core_charge = core(11)
    core_ledger = Q(3**11 + 1) * prod(Q(p + 1, p) for p in forest)
    assert core_ledger == 2**13 * 3**core_charge
    def dyadic_floor(charge):
        return (3**charge).bit_length() - 1

    target = Q(3**8, 2**12)
    for impossible in (3, 5):
        assert Q(3**impossible, 2**dyadic_floor(impossible)) * Q(65536, 65537) > target
    return {
        (fermat, rest)
        for fermat in (4, 6, 7, 8)
        for rest in partitions(8 - fermat)
        if sum(dyadic_floor(v) for v in (fermat, *rest)) == 12
    }


def main():
    assert all(not prime(p) for p in (25, 55, 85, 91, 121, 253, 343, 973, 1015, 2047))
    path7 = Q(8, 7) * max(tail(55), Q(14, 13) * tail(103))
    path31 = Q(32, 31) * max(tail(247), Q(62, 61) * max(tail(853), Q(488, 487) * tail(3895)))
    path127 = Q(128, 127) * tail(1777)
    high = 1 / (1 - Q(8, 3 * 8190))
    B = path7 * path31 * path127 * high
    assert B == Q(6679429120, 5013362101)
    without7 = path31 * path127 * high

    # t >= 7 gives r >= 257, X >= 65536, and the actual inequalities are stronger.
    r_factor = Q(258, 257)
    inv_x = Q(65536, 65537)
    assert B * r_factor < Q(3, 2) * inv_x
    two_charge_caps = {
        "r only": without7,
        "p=11, no 43": Q(12, 11) * tail(175) * path127 * high,
        "p=11 and 43": Q(12, 11) * Q(44, 43) * tail(1375) * high,
        "p=23": Q(24, 23) * tail(367) * without7,
        "p>=29": Q(30, 29) * tail(115) * without7,
    }
    assert Q(12, 11) * Q(32, 31) > Q(9, 8)
    assert Q(12, 11) * Q(44, 43) * Q(128, 127) > Q(9, 8)
    for cap in two_charge_caps.values():
        assert cap * r_factor < Q(9, 8) * inv_x

    # A non-Fermat, unit-charge packet.
    assert B * Q(24, 23) * tail(321) < Q(24, 17)
    assert B * Q(30, 29) * tail(115) < Q(24, 17)
    source11 = Q(12, 11) * max(tail(153), Q(44, 43) * tail(601))
    assert source11 == Q(28, 25)
    assert B * source11 < Q(3, 2) * Q(256, 257)
    assert B * Q(12, 11) * tail(43) < Q(15, 8)

    expected = {
        11: ((7, 17, 67, 83, 331, 661), 3),
        13: ((5, 7, 13, 17, 19, 103, 617, 398581), 4),
        19: ((5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917), 5),
    }
    for e, value in expected.items():
        assert core(e) == value
        assert 3**e <= 2**128
    assert prod((Q(27, 16), Q(3, 2))) * inv_x**2 > 2
    assert prod((Q(27, 16), Q(9, 8), Q(9, 8), Q(9, 8))) * inv_x**4 > 2
    assert labels_for_e11() == {(4, (4,)), (4, (2, 2)), (6, (2,)), (7, (1,)), (8, ())}
    assert Q(4, 3) * Q(45, 41) < Q(3, 2) * Q(256, 257)
    no_five_cap = (without7 * source11
                   * max(Q(24, 23) * tail(321), Q(30, 29) * tail(115))
                   * prod(Q(p + 1, p) * tail(4*p - 1) for p in (29, 41, 47, 53, 59)))
    assert no_five_cap == Q(14731737825280, 9900800342169)
    seed_sum_cap = Q(2**7 + 1, (7 + 2) * 2**(7 + 2))
    assert seed_sum_cap == Q(43, 1536)
    assert no_five_cap < Q(6561, 4096) * (1 - seed_sum_cap) / (1 + Q(1, 2**128))
    print("Verified the q=3 packet inequalities and forced core closures for e=11,13,19.")


if __name__ == "__main__":
    main()
