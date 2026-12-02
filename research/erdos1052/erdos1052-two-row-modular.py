#!/usr/bin/env python3
"""Finite Fermat-prime congruences for the two-row transfer ledger."""

from subprocess import run
from ast import literal_eval


def verify_modulus(prime, order, expected):
    assert prime - 1 & (prime - 2) == 0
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
    fermat_primes = [5, 17, 257, 65537]
    expression = 'v=[' + ','.join(map(str, fermat_primes)) + ']; print(vector(#v,i,isprime(v[i])))\n'
    result = run(['gp', '-fq'], input=expression, text=True, capture_output=True, check=True)
    assert literal_eval(result.stdout) == [1] * len(fermat_primes), result.stderr
    verify_modulus(5, 4, [(1, 1), (3, 2)])
    verify_modulus(17, 8, [(1, 1), (7, 4)])
    verify_modulus(257, 16, [(1, 1), (15, 8)])
    verify_modulus(65537, 32, [(1, 1), (31, 16)])
    assert pow(3, 11, 64) == 59 and pow(3, 16, 64) == 1
    assert all(pow(3, e, 64) != 59 for e in range(1, 16, 2) if e != 11)
    assert (pow(3, 11, 17) + 5) % 17 == 12
    assert {pow(2, n, 17) for n in range(1, 8, 2)} == {2, 8, 15, 9}
    for exponent, divisor in ((97, 11447), (193, 13821503), (257, 535006138814359)):
        assert 1 < divisor < 2**exponent - 1 and pow(2, exponent, divisor) == 1
    assert [h for h in range(33, 353, 32) if all(h % d for d in range(2, int(h**0.5) + 1))] == [97, 193, 257]
    print('Base 3 gives only T=27; every other Mersenne exponent h is at least 353 and 1 modulo 32.')


if __name__ == '__main__':
    verify()
