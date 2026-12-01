#!/usr/bin/env python3
"""Finite residue certificate for two-row unitary-perfect residual ledgers."""

from subprocess import run
from ast import literal_eval


def verify_modulus(prime, order, expected):
    assert pow(2, order // 2, prime) == prime - 1
    assert pow(2, order, prime) == 1
    powers = {pow(2, exponent, prime): exponent for exponent in range(order)}
    assert len(powers) == order
    results = []
    for h in range(1, order, 2):
        u = pow(2, h, prime)
        assert u != 1
        v = (u * u * pow(u - 1, -1, prime)) % prime
        if v in powers:
            results.append((h, (powers[v] - h) % order))
    assert results == expected, (prime, results)
    print(f'Modulo {prime}: (h, c) modulo {order} are {results}.')


def verify():
    tests = [5, 17, 65537, 274177, 5704689200685129054721, 1238926361552897, 2424833, 6487031809, 974849, 319489]
    expression = 'v=[' + ','.join(map(str, tests)) + ']; print(vector(#v,i,isprime(v[i])))\n'
    result = run(['gp', '-fq'], input=expression, text=True, capture_output=True, check=True)
    assert literal_eval(result.stdout) == [1] * len(tests), result.stderr
    verify_modulus(5, 4, [(1, 1), (3, 2)])
    verify_modulus(65537, 32, [(1, 1), (31, 16)])
    verify_modulus(274177, 128, [(1, 1), (127, 64)])
    verify_modulus(5704689200685129054721, 256, [(1, 1), (255, 128)])
    verify_modulus(1238926361552897, 512, [(1, 1), (511, 256)])
    verify_modulus(2424833, 1024, [(1, 1), (1023, 512)])
    verify_modulus(6487031809, 2048, [(1, 1), (2047, 1024)])
    admissible = []
    for prime in (974849, 319489):
        assert pow(2, 2048, prime) == prime - 1 and pow(2, 4096, prime) == 1
        powers = {pow(2, c, prime): c for c in range(4096)}
        assert len(powers) == 4096
        pairs = set()
        for h in range(1, 4096, 2):
            u = pow(2, h, prime)
            v = u*u*pow(u-1, -1, prime) % prime
            if v in powers:
                pairs.add((h, (powers[v]-h) % 4096))
        admissible.append(pairs)
    assert admissible[0] & admissible[1] == {(1, 1), (4095, 2048)}
    print('Combined moduli 974849 and 319489 give h,c ≡ 1 mod 4096.')
    assert pow(3, 11, 64) == 59 and pow(3, 16, 64) == 1
    assert all(pow(3, e, 64) != 59 for e in range(1, 16, 2) if e != 11)
    assert (pow(3, 11, 17) + 5) % 17 == 12
    assert {pow(2, n, 17) for n in range(1, 8, 2)} == {2, 8, 15, 9}
    divisor = 535006138814359
    assert 1 < divisor < 2**257 - 1 and pow(2, 257, divisor) == 1
    assert 513 % 3 == 0
    print('Base 3 gives only T=27; every other Mersenne exponent h is at least 4097 and 1 modulo 4096.')


if __name__ == '__main__':
    verify()
