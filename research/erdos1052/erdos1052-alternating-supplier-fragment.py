"""Verify a finite seed-compatible alternating multiplier fragment.

This is not a unitary perfect number and proves no unbounded-chain claim.
Only trial division and integer modular arithmetic are used.
"""

ROWS = (229459, 458917, 6424837, 12849673, 179895421, 359790841, 5037071773)
MULTIPLIERS = (2, 14, 2, 14, 2, 14)
A = 839511962


def factors(n):
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def order_two(p):
    order = p - 1
    for q in factors(order):
        while order % q == 0 and pow(2, order // q, p) == 1:
            order //= q
    return order


assert len(ROWS) == len(MULTIPLIERS) + 1
for p in ROWS:
    assert factors(p) == {p: 1}
for child, parent, multiplier in zip(ROWS, ROWS[1:], MULTIPLIERS):
    assert parent + 1 == multiplier * child

top = ROWS[-1]
assert order_two(top) == 2 * A
assert pow(2, A, top) == top - 1
assert pow(2, A, top**2) != top**2 - 1
assert all(pow(2, A, p) != p - 1 for p in ROWS[:-1])
assert all(p != 7 for p in ROWS)
assert pow(2, A, 7) != 6
assert all(p % 3 == 1 for p in ROWS)

for p in ROWS:
    print(f"p={p}, ord_2={order_two(p)}, factors(p+1)={factors(p+1)}")
print(f"top seed exponent={A}; top valuation=1; no lower row is a seed divisor")
print("Seven prime rows only: no unitary-perfect completion is claimed.")
