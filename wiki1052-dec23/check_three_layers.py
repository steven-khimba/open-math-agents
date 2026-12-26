"""Exact abundance gaps for forests using a bounded number of copies of 3."""
from fractions import Fraction
from itertools import combinations
from math import gcd, prod
from check_whole import base


def gap(copies, low, high, forbidden=(), simple_five_seven=False, missing=()):
    """Exclude [low, high) by enumerating the prefixes below low."""
    stack = [((), (), frozenset(), copies, Fraction(1))]
    total = largest = 0
    while stack:
        rows, free, bases, left, abundance = stack.pop()
        total += 1
        assert abundance < low, (rows, abundance)
        cutoff = int((2 * (len(free) + left) + 8) / (1 - abundance / low)) + 1
        largest = max(largest, cutoff)
        last = rows[-1] if rows else 1
        for size in range(len(free) + 1):
            for children in combinations(free, size):
                unused = tuple(x for x in free if x not in children)
                for charge in range(left + 1):
                    successor = 2 * 3**charge * prod(children)
                    while successor <= last + 1:
                        successor *= 2
                    while successor <= cutoff + 1:
                        x = successor - 1
                        successor *= 2
                        if x in missing or x % 3 == 0 or any(x % p == 0 for p in forbidden):
                            continue
                        if simple_five_seven and (x % 25 == 0 or x % 49 == 0):
                            continue
                        new_abundance = abundance * Fraction(x + 1, x)
                        if new_abundance >= high:
                            continue
                        p = base(x)
                        if p is not None and p not in bases:
                            stack.append((rows + (x,), unused + (x,), bases | {p},
                                          left - charge, new_abundance))
    print(copies, low, high, forbidden, simple_five_seven, missing, total, largest)


def small_indices():
    """Force partial forests for a=p or a=pq with q dividing F_p."""
    roots = {
        11: (683,), 13: (2731,), 17: (43691,), 19: (174763,),
        23: (2796203,), 29: (59, 3033169), 31: (715827883,),
    }

    def forced(start, descendants, complete=False):
        rows = start + descendants
        copies = 0
        used = set()
        for i, x in enumerate(rows):
            r = base(x)
            assert r is not None and r not in used
            used.add(r)
            value = x + 1
            while value % 3 == 0:
                copies += 1
                value //= 3
            for y in rows[i + 1:]:
                if value % y == 0:
                    value //= y
                    assert value % base(y) != 0
            if complete:
                assert value & (value - 1) == 0
        for i, x in enumerate(rows):
            if i >= len(start):
                assert sum((z + 1) % x == 0 for z in rows[:i]) == 1
        return copies, 5 in used

    for p, primes in roots.items():
        assert 3 * prod(primes) == 2**p + 1
        assert all(base(r) == r for r in primes)
        if p <= 19:
            chain = (683, 19, 5) if p <= 13 else (43691, 11, 331, 83, 7)
            children = chain[1:] if chain[0] == primes[0] else chain
            assert forced(primes, children, complete=True)[0] == 3
        elif p == 23:
            assert forced(primes, (43, 5419, 11, 5, 271, 17))[0] >= 5
        else:
            if p == 31:
                assert (primes[0] + 1) % prod(roots[29]) == 0
                assert (primes[0] + 1) // prod(roots[29]) == 4
            assert all((x + 1) % 5 == 0 for x in roots[29])
        for q in primes:
            start = tuple(r**2 if r == q else r for r in primes)
            if p == 11:
                assert (q*q + 1) % (5 * 46649) == 0
                assert base(46649) == 46649 and (46649 + 1) % 25 == 0
                continue
            descendants = {
                13: (3729181, 1864591, 116537, 19423, 607, 19, 5),
                17: (1369, 137, 5),
                19: (3054210617, 5),
                23: (781875121721, 5),
                29: (43331, 5) if q == 59 else (2837, 5),
                31: (281, 5),
            }
            copies, has_five = forced(start, descendants[p])
            assert copies >= 2 and has_five
    print("Small indices verified")


def small_composites():
    for d, roots in {
        5: (11,), 7: (43,), 9: (19,), 15: (11, 331),
        21: (43, 5419), 25: (11, 251, 4051),
        35: (11, 43, 281, 86171), 49: (43, 4363953127297),
    }.items():
        assert all(base(r) == r for r in roots)
        assert 3**(1 + (d % 3 == 0) + (d % 9 == 0)) * prod(roots) == 2**d + 1
    for x, odd in [
        (11, 3), (43, 11), (19, 5), (5, 3), (331, 83), (83, 21),
        (5419, 5*271), (271, 17), (17, 9), (251, 63), (4051, 1013),
        (1013, 3*169), (169, 5*17), (86171, 3*43*167),
        (4363953127297, 19**2*73*829*99877), (73, 37), (37, 19),
        (121, 61),
    ]:
        assert base(x) is not None
        assert (x + 1) % odd == 0
        power = (x + 1) // odd
        assert power & (power - 1) == 0
    print("Small composite paths verified")


def prime_exponents():
    """Verify the small forced paths and the single-root certificates."""
    for p, factors in {
        43: (2, 3, 7, 43, 127, 337),
        61: (2, 3, 5, 7, 11, 13, 31, 41, 61, 151, 331, 1321),
        79: (2, 3, 7, 79, 2731, 8191, 121369, 22366891),
        101: (2, 5, 11, 31, 41, 101, 251, 601, 1801, 4051, 8101, 268501),
    }.items():
        value = (2**p + 1) // 3
        assert prod(factors)**2 > value and (value - 1) % prod(factors) == 0
        for r in factors:
            assert r == 2 or base(r) == r
            witness = 2 if r in (2, p) else 3
            assert pow(witness, value - 1, value) == 1
            assert gcd(pow(witness, (value - 1) // r, value) - 1, value) == 1

    roots = {
        37: (1777, 25781083), 41: (83,), 47: (165768537521,),
        53: (107,), 59: (1824726041,), 67: (7327657,),
        71: (56409643,), 73: (1753,), 83: (499,), 89: (179,), 97: (971,),
    }
    for p, primes in roots.items():
        for r in primes:
            assert base(r) == r and (2**p + 1) % r == 0
            assert (2**p + 1) % (r*r) != 0
    for x, child in [
        (1777, 7), (25781083, 7), (83, 7), (165768537521, 49),
        (107, 9), (1824726041, 9), (7327657, 13), (7327657, 281833),
        (13, 7), (281833, 7), (56409643, 14102411), (14102411, 131),
        (131, 11), (1753, 877), (877, 439), (439, 5), (439, 11),
        (499, 25), (179, 9), (971, 9),
    ]:
        assert base(x) == x and (x + 1) % child == 0
        if child not in (9, 25, 49):
            assert base(child) == child and (x + 1) % (child * child) != 0
    assert (14102411 + 1) % 3 == (131 + 1) % 3 == 0
    print("Prime exponent certificates verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    gap(0, Fraction(7, 5), Fraction(2))
    gap(1, Fraction(1124, 1000), Fraction(9, 8))
    gap(0, Fraction(4, 3), Fraction(2), simple_five_seven=True)
    for p in (5, 7):
        gap(2, Fraction(8, 5), Fraction(2), (p,))
        gap(1, Fraction(149, 100), Fraction(151, 100), (p,))
    gap(2, Fraction(9, 8) * (1 - Fraction(1, 2**29)),
        Fraction(9, 8) * (1 + Fraction(1, 2**29)))
    gap(1, Fraction(3, 2), Fraction(3, 2) * (1 + Fraction(1, 2**11)),
        (31, 61), simple_five_seven=True)
    for p in (13, 17, 19, 23):
        target = Fraction(9, 8) * (1 + Fraction(1, 2**p))
        margin = Fraction(1, 2**32)
        gap(2, target * (1 - margin), target * (1 + margin),
            (31, 61), simple_five_seven=True)
    small_indices()
    small_composites()
    for j, target in [(2, Fraction(27, 16)), (3, Fraction(81, 64))]:
        gap(j, target * (1 - Fraction(1, 2**37)), target, (31, 61), True)
    target = Fraction(243, 128)
    for x in (11, 13, 19, 23):
        gap(4, target * (1 - Fraction(1, 2**37)), target, (31, 61), True, (x,))
    prime_exponents()
    for missing in [(37, 43), (37, 47), (37, 103), (37, 127),
                    (73, 103), (73, 127), (43, 47, 131), (43, 47, 367),
                    (43, 47, 523), (43, 127), (43, 73, 103)]:
        gap(4, target * (1 - Fraction(1, 2**37)), target, (31, 61), True, missing)
    for copies, missing in [
        (2, ()), (3, (23,)), (3, (37,)), (3, (43,)),
        (4, (11,)), (4, (13,)), (4, (19,)), (4, (37, 43)),
    ]:
        width = 8 if copies == 3 else 7
        gap(copies, target * (1 - Fraction(1, 2**width)), target,
            (31, 61), True, missing)
    assert (1 - Fraction(9, 2999)) / (1 + Fraction(1, 2**11)) > 1 - Fraction(1, 256)
    assert (1 - Fraction(9, 2**42 - 1)) / (1 + Fraction(1, 2**38)) > 1 - Fraction(1, 2**37)
    assert prod(Fraction(x + 1, x) for x in (5, 7, 11, 13, 19, 23, 37, 43, 47)) > target
    for parent, child in [(43, 11), (47, 3), (37, 19), (131, 33),
                          (367, 23), (523, 131), (73, 37)]:
        assert base(parent) == parent and (parent + 1) % child == 0
    print("Additional supply restrictions verified")
