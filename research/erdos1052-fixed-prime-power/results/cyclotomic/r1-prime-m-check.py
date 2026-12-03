#!/usr/bin/env python3
"""Certify bounded prime exponents by ordinary supplier collisions."""

from math import gcd, isqrt, prod
from pathlib import Path


CORES = frozenset((11, 17, 19, 23, 41, 53))


# These archived Cunningham divisors need no primality assumption.
BAD_DIVISORS = {
    281: 91568909,
    457: 6196333979234679466021864314534473,
    587: 2434616217281,
    761: 1567661,
    1019: 223030353552686687144432969,
    1171: 2384970647060589977,
    1283: 790966569629,
    1483: 88843448429056637,
    353: 541028249071570661,
    593: 23360190343863455255753897,
    643: 5926025872693688636842717229,
    683: 4247404264818657138999305956174050798533446150193040233,
    769: 1508116661,
    857: 6871169125116761,
    907: 267301538121080056247956934369,
    953: 2809306768001,
    977: 415313933724293297909,
    1193: 55665356141,
    1291: 5024694586458429351986046167371826130316951956646312584533,
    1321: 57179215517,
    1433: 44461655778705001209464244077,
    1459: 30277164043193,
    1499: 36123396542237915182866917,
    1523: 108020109149,
    1553: 16733127737,
    1801: 23233706849,
    1913: 1591150987961,
}

# Complete prime factorization of (L_-(283)/5) - 1.
FACTORS_283 = {
    2: 2, 3: 3, 5: 1, 11: 1, 29: 1, 31: 1, 41: 1, 43: 1, 71: 1,
    113: 1, 127: 1, 281: 1, 283: 1, 86171: 1, 122921: 1, 1681003: 1,
    7416361: 1, 47392381: 1, 35273039401: 1, 111349165273: 1, 165768537521: 1,
}


def prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def prove_283():
    ell = 283
    t = 2 ** ((ell - 1) // 2)
    root, remainder = divmod(2 * t * t - 2 * t + 1, 5)
    assert remainder == 0 and pow(4, ell, root) == root - 1
    assert prod(p**k for p, k in FACTORS_283.items()) == root - 1
    for p in FACTORS_283:
        assert prime(p)
        assert any(pow(base, root - 1, root) == 1
                   and gcd(pow(base, (root - 1) // p, root) - 1, root) == 1
                   for base in range(2, 100))
    # Pocklington with F = root - 1 proves primality of root.
    assert prime(449) and (root + 1) % 449 == 0 and (449 + 1) % 5 == 0


def prove_chain(ell, edges, excluded):
    suppliers = {3: 5, 5: 0}
    for i, (child, parent) in enumerate(edges):
        assert child != 2 and child not in excluded and prime(child)
        if parent:
            assert parent in suppliers and (parent + 1) % child == 0
        else:
            assert pow(4, ell, child) == child - 1
        if child in suppliers:
            # Repeated input edges would require a separate valuation certificate.
            assert i == len(edges) - 1 and suppliers[child] != parent
            return
        suppliers[child] = parent
    raise AssertionError(f"missing collision at ell={ell}")


def main():
    proven = {283, 443, 601}
    common = [(7213, 0), (3607, 7213)]
    prove_chain(601, common + [(11, 3607), (3, 11)], CORES - {11})
    prove_chain(601, common + [(41, 3607), (3, 41)], {11})
    prove_283()
    root_443 = 773339215189
    assert prime(root_443) and pow(4, 443, root_443) == root_443 - 1 and root_443 % 5 == 4
    for ell, divisor in BAD_DIVISORS.items():
        seed = (4**ell + 1) // 5
        assert seed % divisor == 0 and divisor % 3 == 2
        assert gcd(divisor, prod(CORES)) == 1
        proven.add(ell)
    table = Path(__file__).with_name('r1-prime-m-chains.txt')
    for line in table.read_text().splitlines():
        label, *edges = line.split()
        ell = int(label)
        assert ell not in proven
        prove_chain(ell, [tuple(map(int, e.split(':'))) for e in edges], CORES)
        proven.add(ell)
    expected = {p for p in range(281, 1979) if p % 8 in (1, 3) and prime(p)}
    assert proven == expected
    print(f"Verified ordinary supplier collisions for all {len(proven)} permitted primes below 1979.")


if __name__ == '__main__':
    main()
