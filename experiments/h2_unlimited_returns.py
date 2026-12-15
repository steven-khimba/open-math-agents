"""Path bound with arbitrarily many returns to one repeated odd prime."""

from fractions import Fraction as Q
from math import isqrt
from functools import lru_cache


@lru_cache(None)
def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def screen(z, phase, min_e=3, min_a=28, limit=50000):
    upper = Q(5, 4) if phase == 1 else Q(3, 2)
    lower = upper / (1 + Q(1, z**min_e)) / (1 + Q(1, 2**min_a))
    if phase != 1:
        lower *= Q(17, 18)
    visits = 0
    peak = 0

    def visit(ep, a, last):
        nonlocal visits, peak
        visits += 1
        if a >= lower or visits > limit:
            return ep, a, last
        # All starts above H either consume an endpoint or have successor
        # 2^k z^b. For z^b<=H sum <=4/H at each b, then <=2z/((z-1)H).
        floor = max(last, int(a / (upper - a)))
        need = 1 - a / lower
        H = floor
        while True:
            d = 1
            r = 0
            while d <= H:
                r += 1
                d *= z
            if (2 * len(ep) + 4 * r + 3) * need.denominator < H * need.numerator:
                break
            H *= 2
        peak = max(peak, H)
        if H == floor:
            return
        products = [(1, frozenset())]
        for q in sorted(ep):
            products += [
                (d * q, children | {q})
                for d, children in products
                if 2 * d * q <= H + 1
            ]
        rows = []
        for d, children in products:
            while 2 * d <= H + 1:
                x = 2 * d
                while x <= floor + 1:
                    x *= 2
                while x <= H + 1:
                    p = x - 1
                    if p % 3 == 1 and p != z and prime(p):
                        rows.append((p, children))
                    x *= 2
                d *= z
        for p, children in sorted(rows):
            hit = visit((ep - children) | {p}, a * Q(p + 1, p), p)
            if hit:
                return hit

    hit = visit(frozenset(), Q(1), 5)
    return visits, peak, hit


def exceptions(bases):
    # z itself may be the negative Fermat factor. If this happens,
    # ord_z(2) = 2^(t+1) <= z-1. Check all possible t>=1.
    return {
        (z, t)
        for z in bases
        if z % 3 == 2
        for t in range(1, z.bit_length())
        if (2 << (t)) <= z - 1 and pow(2, 1 << t, z) == z - 1
    }


def small_cases():
    # The proof in the accompanying note treats 1--6 directly.
    # Check its exact inequalities and the seed/edge data for 10--26.
    from math import prod

    if not (Q(8, 7) * (1 + Q(1, 7**3)) < Q(16, 13)):
        raise ValueError("A=6 with simple 7")
    if not (Q(14, 13) * Q(20, 19) * Q(32, 31) * (1 + Q(1, 7**3)) < Q(16, 13)):
        raise ValueError("A=6")
    if not Q(128, 65) * Q(38, 37) > 2:
        raise ValueError("A=18")
    for a, roots in [
        (1, [3]),
        (2, [5]),
        (3, [3, 3]),
        (4, [17]),
        (5, [3, 11]),
        (6, [5]),
        (10, [5, 5]),
        (14, [5, 29, 113]),
        (18, [5, 13, 37, 109]),
        (22, [5, 397, 2113]),
        (26, [5, 53, 1613]),
    ]:
        if (2**a + 1) % prod(roots) or not all(prime(q) for q in roots):
            raise ValueError((a, roots))
    for p, q in [
        (5, 3),
        (11, 3),
        (13, 7),
        (17, 3),
        (29, 3),
        (113, 3),
        (37, 19),
        (109, 5),
        (19, 5),
        (397, 199),
        (199, 5),
        (2113, 151),
        (151, 19),
        (53, 3),
        (1613, 3),
    ]:
        if not (prime(p) and prime(q) and (p + 1) % q == 0):
            raise ValueError((p, q))
    if Q(33, 32) > Q(65, 64) * Q(18, 17):
        raise ValueError("odd A=5 lower bound")
    if (17 + 1) % 9:
        raise ValueError("A=4")


if __name__ == "__main__":
    small_cases()
    bases = [z for z in range(3, 1269, 2) if prime(z)]
    if len(bases) != 204 or exceptions(bases) != {(5, 1), (17, 2), (257, 3), (641, 5)}:
        raise ValueError("unexpected Fermat exceptions")
    # For the exceptional pair (641,5), two forced rows supply 3.
    if 2**32 + 1 != 641 * 6700417 or not all(
        prime(q) for q in (6700417, 3350209, 335021, 5)
    ):
        raise ValueError("Fermat factor")
    for p, q in [
        (6700417, 3350209),
        (3350209, 335021),
        (3350209, 5),
        (335021, 3),
        (5, 3),
    ]:
        if (p + 1) % q:
            raise ValueError((p, q))
    surviving = {3, 5, 17, 257}
    totals = [0, 0]
    for phase in (1, 2):
        for z in bases[2:]:
            min_e = 4 if z == 97 else 3
            if z == 97 and (97**3 + 1) % 49:
                raise ValueError("missing cube obstruction")
            v, h, hit = screen(z, phase, min_e, 28 if phase == 1 else 6)
            totals[phase - 1] += v
            if hit:
                if phase != 1 or z not in {11, 17, 19, 23, 41, 53}:
                    raise ValueError((phase, z, hit))
                surviving.add(z)
    if surviving != {3, 5, 11, 17, 19, 23, 41, 53, 257}:
        raise ValueError(surviving)
    print("Visits by case", totals, "remaining bases", sorted(surviving))
