"""Check arithmetic of the forced unary paths at pq for v_3(n)=19."""
from fractions import Fraction as F
from math import gcd, isqrt, prod
from check_closed_three import TREES
from check_mersenne_parent_gap import PERIOD, possible
from check_whole import base


def prime(x):
    return x >= 2 and (x == 2 or x % 2 == 1 and
                       all(x % d for d in range(3, isqrt(x) + 1, 2)))


def check_paths():
    # Upper bounds on the retained path sum when a required step is missing.
    cases = (
        (F(2, 3), F(1, 48), F(1, 4), F(1, 64), F(1, 24)),
        (F(2, 3), F(1, 24), F(1, 96), F(1, 4), F(1, 64), F(1, 96)),
        (F(1, 3), F(1, 24), F(1, 2), F(1, 24)),
        (F(1, 3), F(1, 12), F(1, 48), F(1, 2), F(1, 24)),
        (F(1, 2), F(1, 4), F(1, 8), F(1, 32), F(1, 24)),
        (F(1, 3), F(1, 12), F(1, 24), F(1, 4), F(1, 8), F(1, 16),
         F(1, 96), F(1, 64), F(1, 24)),
    )
    assert all(sum(terms) < 1 - F(1, 1024) for terms in cases)
    assert F(2, 3) + F(1, 4) + F(1, 8) > 1 + F(1, 64)
    assert F(2, 3) + F(1, 4) + F(1, 6) > 1 + F(1, 64)
    assert (3 * pow(2, 4, 31) - 17) % 31 == 0
    assert (3 * pow(2, 3, 11) - 35) % 11 == 0
    assert (3 * pow(2, 23, 19) - 1) % 19 == 0
    assert (3 * pow(2, 47, 23) - 1) % 23 == 0
    assert (pow(2, 74, 23) - 3) % 23 == 0


def check_indices():
    # GIMPS list through the verified range, excluding indices below 39.
    indices = [
        61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423,
        9689, 9941, 11213, 19937, 21701, 23209, 44497, 86243, 110503,
        132049, 216091, 756839, 859433, 1257787, 1398269, 2976221,
        3021377, 6972593, 13466917, 20996011, 24036583, 25964951,
        30402457, 32582657, 37156667, 42643801, 43112609, 57885161,
        74207281, 77232917, 82589933,
    ]
    candidates = [m - 2 for m in indices if prime(m - 2)]
    assert candidates == [59, 1277, 4421, 110501, 132047, 20996009,
                          24036581, 74207279]
    survivors = [p for p in candidates if p % 12 == 5 and p % 60 == 17 or
                 p % 12 == 11 and p % 36 != 23 and p % 132 not in (47, 71)]
    assert survivors == [1277]
    assert (3 * pow(2, 1276, 421) - 1) % 421 == 0
    print("All 43 Mersenne indices checked. No survivor below 84,535,393.")
    check_first_index(indices)


def check_first_index(indices):
    """Test the other Mersenne alternative, with p itself the index."""
    for p, factors, child, forbidden in [
        (61, (2, 3, 5, 7, 11, 13, 31, 41, 61, 151, 331, 1321), 2833, 13),
        (127, (2, 3, 7, 19, 43, 73, 127, 337, 5419, 92737, 649657, 77158673929), 11, 11),
    ]:
        root = (2**p + 1) // 3
        assert prod(factors)**2 > root and (root - 1) % prod(factors) == 0
        for d in factors:
            assert d == 2 or base(d) == d
            w = 2 if d in (2, p) else 3
            assert pow(w, root - 1, root) == 1
            assert gcd(pow(w, (root - 1) // d, root) - 1, root) == 1
        assert (root + 1) % child == 0 and base(child) == child
        if child != forbidden:
            assert (root + 1) % (child * child) != 0 and (child + 1) % forbidden == 0
        assert forbidden in TREES[19]
    paths = {
        89: (179,), 107: (643,), 521: (501203,), 607: (115331,),
        1279: (706009,), 2203: (13219,), 2281: (95803, 43),
        9689: (19379,), 21701: (43403, 3617), 23209: (4688219,),
        44497: (2135857, 6173), 756839: (1640826953,),
        859433: (1718867, 143239), 1257787: (20124593,),
        13466917: (2262442057,), 24036583: (11681779339,),
        25964951: (155789707, 337), 37156667: (297253337, 1338979),
        43112609: (86225219,), 57885161: (7061989643,),
    }
    for p, path in paths.items():
        root = path[0]
        assert root > 2*p and pow(2, p, root) == root - 1
        assert pow(2, p, root*root) != root*root - 1
        assert all(base(x) == x for x in path)
        for x, y in zip(path, path[1:]):
            assert (x + 1) % y == 0 and (x + 1) % (y*y) != 0
        if p == 21701:
            assert (root + 1) % 3 == 0
            assert (path[-1] + 1) % 27 == 0
        else:
            assert gcd(path[-1] + 1, prod(TREES[19])) > 1
    survivors = [p for p in indices if p not in paths and p not in (61, 127)]
    assert len(survivors) == 21 and survivors[0] == 3217
    print("First-index alternative:", survivors)
    remaining = {}
    for d in range(3, 18, 2):
        remaining[d] = [p for p in survivors if prime(2*p-d)
                        and possible(p % PERIOD, (2*p-d) % PERIOD, d)]
    assert remaining == {
        3: [], 5: [4253, 19937, 3021377], 7: [], 9: [2976221],
        11: [19937, 1398269], 13: [], 15: [30402457], 17: [11213],
    }
    for d, r, s in [(9, 142858393, 7), (17, 44819, 5)]:
        p, = remaining[d]
        q = 2*p-d
        assert base(r) == r and pow(2, q, r) == r-1 and pow(2, q, r*r) != r*r-1
        assert (r+1) % s == 0 and s in TREES[19]
    print("Verified exclusions at distances 3, 7, 9, 13 and 17 below 2p.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_paths()
    check_indices()
