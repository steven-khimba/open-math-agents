#!/usr/bin/env python3
"""Exact residue replay for the three-row nonprimitive terminal family."""

from ast import literal_eval
from subprocess import run


FERMAT = (5, 17, 257, 65537)


def order_two(prime):
    order = 1
    while pow(2, order, prime) != 1:
        order += 1
    return order


def inverse_pairs(prime, fixed_c=None):
    order = order_two(prime)
    powers = {pow(2, n, prime): n for n in range(order)}
    cs = (fixed_c % order,) if fixed_c is not None else range(1, order, 2)
    pairs = []
    for d in range(order):
        for c in cs:
            q = (pow(2, c, prime) - 1) % prime
            p = (pow(2, d, prime) * q - 1) % prime
            if p in (0, prime - 1):
                continue
            target = (pow(p, -1, prime) + 1) % prime
            if target in powers and powers[target] % 2:
                pairs.append((d, c, powers[target]))
    return order, pairs


def verify():
    expression = "v=[" + ",".join(map(str, FERMAT)) + "]; print(vector(#v,i,isprime(v[i])))\n"
    result = run(["gp", "-fq"], input=expression, text=True,
                 capture_output=True, check=True)
    assert literal_eval(result.stdout) == [1, 1, 1, 1]

    expected = {
        5: [(0, 3, 1), (1, 1, 1), (1, 3, 3), (2, 1, 3)],
        17: [(1, 1, 1), (1, 7, 7), (4, 1, 7), (5, 5, 3),
             (6, 3, 3), (6, 5, 5), (6, 7, 1), (7, 3, 5)],
        257: [(1, 1, 1), (1, 15, 15), (8, 1, 15), (10, 15, 1)],
        65537: [(1, 1, 1), (1, 31, 31), (16, 1, 31), (18, 31, 1)],
    }
    for prime in FERMAT:
        order, pairs = inverse_pairs(prime)
        assert pairs == expected[prime], (prime, pairs)
        print(f"mod {prime}, order {order}: {pairs}")

    # Replay the successive intersections used in the proof.
    assert [x for x in expected[5] if x[0] % 2] == [
        (1, 1, 1), (1, 3, 3)
    ]
    assert [x for x in expected[17]
            if x[0] % 4 == 1 and x[1] % 4 == x[2] % 4] == [
        (1, 1, 1), (1, 7, 7)
    ]
    assert [x for x in expected[257]
            if x[0] % 8 == 1 and x[1] % 8 == x[2] % 8] == [
        (1, 1, 1), (1, 15, 15)
    ]
    assert [x for x in expected[65537]
            if x[0] % 16 == 1 and x[1] % 16 == x[2] % 16] == [
        (1, 1, 1), (1, 31, 31)
    ]

    # q=3.  Full inverse reduction excludes d>=8 modulo 257.
    assert inverse_pairs(257, fixed_c=2)[1] == []
    # At d=3, p=23 and e=-1 mod 8.  No odd z works modulo 257.
    prime = 257
    powers = {pow(2, n, prime): n for n in range(256)}
    p = 23
    inv = pow(p + 1, -1, prime)
    candidates = []
    for e in range(7, 256, 8):
        target = ((pow(p, e, prime) + 1) * inv + 1) % prime
        if target in powers and powers[target] % 2:
            candidates.append((e, powers[target]))
    assert candidates == [], candidates
    # d=2: p=11.  e=7 mod 12 and z=1 mod 20 contradict the equation
    # 11^e + 13 = 12*2^z modulo 13.
    assert pow(11, 7, 13) == 2
    assert [12 * pow(2, z, 13) % 13 for z in (1, 21, 41)] == [11, 8, 7]
    print("q=3: d=2, d=3 and all d>=4 are excluded.")


if __name__ == "__main__":
    verify()
