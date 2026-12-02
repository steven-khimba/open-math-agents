#!/usr/bin/env python3
"""Exact residue replay for the three-row terminal Mersenne family."""

from ast import literal_eval
from subprocess import run


FERMAT = ((5, 4, 2), (17, 8, 4), (257, 16, 8), (65537, 32, 16))


def gp_primes(values):
    expression = "v=[" + ",".join(map(str, values)) + "]; print(vector(#v,i,isprime(v[i])))\n"
    result = run(["gp", "-fq"], input=expression, text=True,
                 capture_output=True, check=True)
    assert literal_eval(result.stdout) == [1] * len(values), result.stderr


def multiplicative_order(value, prime):
    remaining = prime - 1
    factors = []
    divisor = 2
    while divisor * divisor <= remaining:
        if remaining % divisor == 0:
            factors.append(divisor)
            while remaining % divisor == 0:
                remaining //= divisor
        divisor += 1
    if remaining > 1:
        factors.append(remaining)
    order = prime - 1
    for divisor in factors:
        while order % divisor == 0 and pow(value, order // divisor, prime) == 1:
            order //= divisor
    return order


def odd_table(prime, order):
    powers = {pow(2, exponent, prime): exponent for exponent in range(order)}
    triples = []
    for d in range(1, order, 2):
        for z in range(1, order, 2):
            r = (pow(2, z, prime) - 1) % prime
            p = (pow(2, d, prime) * r - 1) % prime
            if p in (0, prime - 1):
                continue
            target = (p + 1) * pow(p, -1, prime) % prime
            if target in powers and powers[target] % 2:
                triples.append((d, z, powers[target]))
    return triples


def verify_fermat_chain():
    gp_primes([prime for prime, _, _ in FERMAT])
    expected = {
        5: [(1, 1, 1), (1, 3, 3)],
        17: [(1, 1, 1), (1, 7, 7), (5, 5, 3), (7, 3, 5)],
        257: [(1, 1, 1), (1, 15, 15)],
        65537: [(1, 1, 1), (1, 31, 31)],
    }
    tables = {}
    for prime, order, threshold in FERMAT:
        assert prime - 1 == 2**threshold
        assert multiplicative_order(2, prime) == order
        table = odd_table(prime, order)
        assert table == expected[prime], (prime, table)
        tables[order] = table
    assert [row for row in tables[8]
            if tuple(value % 4 for value in row) in tables[4]] == [
                (1, 1, 1), (1, 7, 7)]
    assert [row for row in tables[16]
            if tuple(value % 8 for value in row) in ((1, 1, 1), (1, 7, 7))] == [
                (1, 1, 1), (1, 15, 15)]
    assert [row for row in tables[32]
            if tuple(value % 16 for value in row) in ((1, 1, 1), (1, 15, 15))] == [
                (1, 1, 1), (1, 31, 31)]


def verify_three_branch():
    def table(prime, order):
        powers = {pow(2, exponent, prime): exponent for exponent in range(order)}
        result = []
        for d in range(order):
            p = (3 * pow(2, d, prime) - 1) % prime
            if p in (0, prime - 1):
                continue
            target = (p + 1) * pow(p, -1, prime) % prime
            if target in powers and powers[target] % 2:
                result.append((d, powers[target]))
        return result

    assert table(5, 4) == [(2, 1), (3, 3)]
    assert table(17, 8) == [(1, 3), (2, 5)]
    assert [(d, c) for d, c in table(17, 8)
            if (d % 4, c % 4) in table(5, 4)] == [(2, 5)]

    # d=3: p=23 and e=-1 mod 8.  No residue e modulo 256 works.
    prime = 257
    powers = {pow(2, exponent, prime): exponent for exponent in range(16)}
    assert all(
        ((pow(23, exponent, prime) + 1) * pow(24, -1, prime) + 1) % prime not in powers
        for exponent in range(prime - 1) if exponent % 8 == 7
    )

    # With d>=8, inverse reduction modulo 257 gives no odd c for r=3.
    assert all(
        (lambda p: p in (0, prime - 1) or
         ((p + 1) * pow(p, -1, prime)) % prime not in powers or
         powers[((p + 1) * pow(p, -1, prime)) % prime] % 2 == 0)(
            (3 * pow(2, d, prime) - 1) % prime)
        for d in range(16)
    )


def verify_641():
    prime = 641
    gp_primes([prime])
    assert multiplicative_order(2, prime) == 64
    candidates = [
        (d, z, c)
        for d in range(64) for z in range(64) for c in range(64)
        if d % 32 == 1 and z % 32 in (1, 31) and c % 32 == z % 32
    ]
    survivors = []
    for d, z, c in candidates:
        r = (pow(2, z, prime) - 1) % prime
        p = (pow(2, d, prime) * r - 1) % prime
        if p == 0:
            continue
        order = multiplicative_order(p, prime)
        if order & (order - 1) == 0:
            if (pow(2, c, prime) - 1) % prime != pow(p, -1, prime):
                continue
        survivors.append((d, z, c))
    expected = [
        (1, 1, 1), (1, 33, 1), (1, 33, 33),
        (1, 63, 63), (33, 1, 1), (33, 1, 33),
    ]
    assert survivors == expected, survivors

    factor = 11447
    gp_primes([factor])
    assert 1 < factor < 2**97 - 1 and pow(2, 97, factor) == 1

    factors = (7, 3, 5, 31, 3)
    for multiplier, factor in enumerate(factors, start=1):
        value = multiplier * 2**33 - 1
        assert value % factor == 0 and value != factor
    first_prime_exponent = 6 * 2**33 - 1
    gp_primes([first_prime_exponent])
    assert first_prime_exponent == 51_539_607_551
    assert (first_prime_exponent - 2) * 225 == 11_596_411_698_525


if __name__ == "__main__":
    verify_fermat_chain()
    verify_three_branch()
    verify_641()
    print("Terminal Mersenne sieve verified: r=3 excluded; d>=33 and z,c>=127.")
    print("Also e>=51,539,607,551 and c>11,596,411,698,525.")
