"""Small-charge layer tests for the sole repeated 3^11 and 3^13 cases."""

from sympy import isprime, factorint
from h2_low_forest import setup, prefixes, CUTOFF, Q


def next_rows(ep, c, floor, bound):
    products = [(1, frozenset())]
    for q in sorted(ep):
        products += [
            (d * q, children | {q})
            for d, children in products
            if 2 * d * q <= bound + 1
        ]
    for d, children in products:
        for j in range(c + 1):
            value = 2 * d * 3**j
            while value <= bound + 1:
                if value - 1 > floor:
                    yield value - 1, children, j, d
                value *= 2


def layer(e, cap, centre, bits):
    fixed, _, _ = setup(e, None)
    if e == 11 and cap == 4:
        fixed.add(5)
    low = centre / (1 + Q(1, 2**bits))
    high = centre * (1 + Q(1, 2**bits))
    count = 0

    def visit(ep, c, a, after):
        nonlocal count
        count += 1
        if a >= low:
            return ep, c, a
        bound = int((2 * (len(ep) + c) + 4) * low / (low - a))
        floor = max(after, int(a / (high - a)))
        for p, children, j, _ in next_rows(ep, c, floor, bound):
            if p not in fixed and (p >= 2**64 or isprime(p)):
                hit = visit((ep - children) | {p}, c - j, a * Q(p + 1, p), p)
                if hit:
                    return hit

    for ep, c, a in prefixes(fixed, cap, high):
        hit = visit(ep, c, a, CUTOFF)
        if hit:
            return count, hit
    return count, None


def collision(e, d):
    fixed, _, _ = setup(e, None)
    seen = set(fixed)
    todo = [2**d]
    while todo:
        source = todo.pop()
        factors = factorint(source + 1)
        for q, j in factors.items():
            if q <= 3:
                continue
            if q in seen or j > 1:
                return q
            seen.add(q)
            todo.append(q)
    raise ValueError((e, d))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for e in [11, 13]:
        print(
            e,
            [
                (d, collision(e, d))
                for d in range(17, 63, 2)
                if d * min(factorint(d)) >= 257
            ],
        )
    for e, i in [(11, 1), (11, 2), (11, 4), (13, 2)]:
        centre = Q(3**i, 2 ** ((3**i).bit_length() - 1))
        bits = 63 if i == 4 else 32
        count, hit = layer(e, i, centre, bits)
        print(e, i, bits, count, hit, flush=True)
        assert hit is None
