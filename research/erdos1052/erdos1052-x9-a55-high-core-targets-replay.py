"""Replay the exact arithmetic in the a=55 high-core target note."""

from fractions import Fraction

from sympy import factorint, isprime


SEED = 2**55 + 1
Q = 48_912_491

assert factorint(SEED) == {3: 1, 11: 2, 683: 1, 2971: 1, Q: 1}
assert all(isprime(p) for p in (3, 11, 683, 2971, Q, 743, 61, 31))
assert 2971 + 1 == 4 * 743
assert 11**2 + 1 == 2 * 61
assert 61 + 1 == 2 * 31
assert 31 + 1 == 2**5

D_u_repeated = SEED // 3
D_u_simple = SEED // (3 * 2971) * 743
assert D_u_repeated == 11**2 * 683 * 2971 * Q
assert D_u_simple == 11**2 * 683 * 743 * Q
assert Fraction(2**54, D_u_repeated) == Fraction(3 * 2**54, SEED)
assert Fraction(2**52, D_u_simple) == Fraction(3 * 2971 * 2**52, 743 * SEED)

D_h_repeated = 683 * 2971 * Q
D_h_simple = 683 * 743 * Q
assert Fraction(2**47, D_h_repeated) == Fraction(2**54, D_u_repeated) / Fraction(128, 121)
assert Fraction(2**45, D_h_simple) == Fraction(2**52, D_u_simple) / Fraction(128, 121)

assert (D_h_repeated % 15, D_h_simple % 15) == (13, 14)
assert (pow(2, 47, 15) * pow(D_h_repeated, -1, 15)) % 15 == 11
assert (pow(2, 45, 15) * pow(D_h_simple, -1, 15)) % 15 == 13
assert tuple(((r + 1) * pow(r, -1, 15)) % 15 for r in (1, 7, 13)) == (2, 14, 8)

for cost, transfer, n_parity, weighted_mod4 in (
    (47, D_h_repeated, 1, 2),
    (45, D_h_simple, 0, 1),
):
    target = pow(2, cost, 15) * pow(transfer, -1, 15) % 15
    solutions = []
    for n1 in range(8):
        for n7 in range(8):
            for n13 in range(8):
                lhs = pow(2, n1, 15) * pow(14, n7, 15) * pow(8, n13, 15) % 15
                if lhs == target:
                    solutions.append((n1, n7, n13))
    assert solutions
    assert all(n7 % 2 == 1 for _, n7, _ in solutions)
    assert all((n1 + 3 * n13) % 4 == weighted_mod4 for n1, _, n13 in solutions)
    assert all((n1 + n7 + n13) % 2 == n_parity for n1, n7, n13 in solutions)

print(
    "a=55 high-core targets verified:",
    float(Fraction(2**47, D_h_repeated)),
    float(Fraction(2**45, D_h_simple)),
)
