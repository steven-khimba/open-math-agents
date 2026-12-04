"""Replay the descending tail for two square suppliers of a Fermat seed cube."""

from collections import Counter
from functools import cache
from itertools import combinations
from math import isqrt


@cache
def odd_factors(value):
    factors = {}
    while value % 2 == 0:
        value //= 2
    divisor = 3
    while divisor * divisor <= value:
        while value % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            value //= divisor
        divisor += 2
    if value > 1:
        factors[value] = 1
    return factors


def square_supplier_bases(p):
    """All odd prime q with q² < p³ and v_p(q²+1) = 1."""
    root = isqrt(p - 1)
    assert root * root == p - 1
    height_limit = isqrt(p**3 - 1)
    return sorted(
        q
        for residue in (root, p - root)
        for q in range(residue, height_limit + 1, p)
        if q > 1 and q % 2 and odd_factors(q) == {q: 1}
        and (q * q + 1) % (p * p) != 0
    )


def check_pair(p, smaller_base, larger_base):
    """Return a rejection reason or None if the suffix checks allow the pair."""
    smaller = smaller_base**2
    larger = larger_base**2
    seed = p**3
    smaller_output = odd_factors(smaller + 1)
    larger_output = odd_factors(larger + 1)

    upper_output = Counter(odd_factors(seed + 1))
    available = Counter(upper_output)
    available.update(smaller_output)
    available.update(larger_output)
    assert available.pop(p) == 2  # The binary seed supplies the third copy.

    processed = {p}
    previous_row = seed
    while available:
        row, base = max((base**e, base) for base, e in available.items())
        if row <= larger:
            break
        if row >= previous_row or base in (smaller_base, larger_base):
            return "impossible order"
        del available[base]
        processed.add(base)
        previous_row = row
        output = odd_factors(row + 1)
        if processed.intersection(output):
            return "upward payment in the tail"
        available.update(output)
        upper_output.update(output)

    if larger_base not in smaller_output and larger_base not in upper_output:
        return "no second supplier to the larger square"
    return None


if __name__ == "__main__":
    for p, expected_candidates in ((3, 0), (5, 1), (17, 2), (257, 6), (65537, 32)):
        # Two odd square donors require -1 to be a square modulo p.
        candidates = square_supplier_bases(p) if p % 4 == 1 else []
        assert len(candidates) == expected_candidates
        reasons = Counter(check_pair(p, x, y) for x, y in combinations(candidates, 2))
        assert None not in reasons, (p, reasons)
        print(f"p = {p}, {len(candidates)} candidates, rejections = {dict(reasons)}")
