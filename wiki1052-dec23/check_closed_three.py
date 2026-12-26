"""Closed trees at 3 and exact gaps for the remaining binary groups."""
from fractions import Fraction
from math import gcd, prod
from check_three_layers import gap
from check_whole import base


TREES = {
    7: (547, 137, 23),
    11: (67, 661, 17, 331, 83, 7),
    13: (398581, 17, 19, 617, 5, 103, 13, 7),
    19: (2851, 101917, 23, 31, 131, 389, 11, 5, 13, 7),
}
BUDGET = {7: 4, 11: 7, 13: 8, 19: 13}
EPS = Fraction(1, 2**37)


def verify_tree(e):
    rows = (3**e,) + TREES[e]
    assert len(set(rows)) == len(rows)
    assert all(base(r) == r for r in rows[1:])
    used = set()
    copies = 0
    for i, x in enumerate(rows):
        y = x + 1
        while y % 3 == 0:
            copies += 1
            y //= 3
        for r in rows[i + 1:]:
            if y % r == 0:
                assert r not in used
                used.add(r)
                y //= r
        assert y & (y - 1) == 0
    assert used == set(rows[1:])
    assert e - 1 - copies == BUDGET[e]
    assert 2 * prod(Fraction(x, x+1) for x in rows) == target(BUDGET[e] + 1)


def target(j):
    return Fraction(3**j, 2**((3**j).bit_length() - 1))


def first(e, j, missing=()):
    y = target(j + 1)
    gap(j, y * (1 - EPS), y, TREES[e], True, missing)


def remaining(e, j, forbidden=(), missing=(), width=EPS):
    y = target(j)
    gap(j, y, y * (1 + width), TREES[e] + forbidden, True, missing)


def small_composites():
    for d, path in [
        (27, (87211, 21803, 79, 5)), (33, (67,)), (39, (22366891, 10039, 5)),
        (55, (48912491, 5749, 25)), (65, (409891, 7)),
        (77, (78233, 17)), (91, (224771, 18731, 7)), (121, (117371, 9781, 67)),
    ]:
        r = path[0]
        assert (2**d + 1) % r == 0 and (2**d + 1) % (r*r) != 0
        assert all(base(x) == x for x in path if x != 25)
        for x, y in zip(path, path[1:]):
            assert (x + 1) % y == 0
            if y != 25:
                assert (x + 1) % (y*y) != 0
    print("Small composite paths verified")
    r = 4929910764223610387
    d = 4651012967
    assert base(d) == d and d*d > r and (r - 1) % d == 0
    assert pow(3, r - 1, r) == 1 and gcd(pow(3, (r - 1) // d, r) - 1, r) == 1
    assert (2**169 + 1) % r == 0 and (2**169 + 1) % (r*r) != 0
    assert (r + 1) % 17 == 0
    print("Index 169 verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for e in TREES:
        verify_tree(e)
    small_composites()
    for j in (2, 3, 4):
        first(7, j, (31,))
    remaining(7, 1, (31,), width=Fraction(1, 2**11))
    remaining(7, 2, (31,), width=Fraction(1, 2**15))
    for x in (5, 31):
        first(11, 3, (x,))
    remaining(11, 4, (5, 31))
    for j in (1, 2, 3):
        remaining(11, j)
    for j in (1, 3):
        remaining(11, j, (5,), width=Fraction(1, 2**13))
    first(13, 4)
    for j in (1, 2, 3, 5):
        remaining(13, j)
    for j in range(1, 6):
        first(19, j)
    for j in (1, 2, 3, 4, 5, 6, 8, 9, 10):
        remaining(19, j)
    for pair in [(17, 47), (17, 53), (17, 127)]:
        first(19, 6, pair)
        remaining(19, 7, missing=pair)
    for j in range(6):
        y = target(j + 1)
        gap(j, y, y * (1 + 2*EPS), TREES[19], True)
    first(19, 6, (47, 53, 127, 271))
    for pair in [(17, 383), (47, 53, 127, 383), (47, 53, 127, 271),
                 (47, 53, 127, 541)]:
        gap(6, target(7), target(7) * (1 + 2*EPS), TREES[19], True, pair)
    for pair in [(17, 383), (47, 53, 127, 383)]:
        first(19, 6, pair)
    for pair in [(17, 47), (17, 53), (17, 127)]:
        gap(6, target(7), target(7) * (1 + 2*EPS), TREES[19], True, pair)
    for p in (1, 7):
        assert (3*pow(2, p+1, 7) - 5) % 7 == 0
    assert (3*pow(2, 6, 5) - 17) % 5 == 0
    assert (3*pow(2, 5, 5) - 11) % 5 == 0
    assert (3*pow(2, 4, 5) - 23) % 5 == 0
    assert (pow(2, 7, 7) - 9) % 7 == 0
    assert Fraction(1, 48) + Fraction(1, 64) + Fraction(1, 24) < Fraction(1, 12)
    for r in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        for j in range(6):
            y = target(j + 1) / (1 + Fraction(1, 2**r))
            gap(j, y * (1 - 2*EPS), y * (1 + 2*EPS), TREES[19], True)
    for j in range(6):
        y = target(j + 1)
        gap(j, y * (1 - 2*EPS), y, TREES[19], True)
    assert 2**5 + 1 == 3*11 and 2**7 + 1 == 3*43
    assert base(43) == 43 and (43**2 + 1) % 25 == 0
    for j in range(8):
        y = target(j + 2)
        assert y > (1 + EPS)**2
        if j != 5:
            assert y > target(7) * (1 + EPS)**3
    print("Closed-tree checks verified")
