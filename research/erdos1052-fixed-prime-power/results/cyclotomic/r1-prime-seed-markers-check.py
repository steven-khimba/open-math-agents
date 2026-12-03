#!/usr/bin/env python3
"""Check root charge residues and forced child paths of prime seed packets."""

from math import gcd, isqrt, prod

PLUS = {
    0: (7,),
    1: (73, 37, 19, 5),
    2: (262657, 11, 3),
    3: (2593, 1297, 11, 3),
    4: (487, 61, 31),
    5: (80191, 179, 3),
    6: (39367, 19, 5),
}
MINUS = {
    (2, 0): (241, 11, 3),
    (2, 1): (433, 7),
    (2, 2): (33975937, 31),
    (3, 0): (97,),
    (3, 1): (487824887233, 19181, 3),
    (3, 2): (209924353, 829, 5),
    (4, 0): (193, 97),
    (4, 1): (6337, 3169, 5),
    (5, 0): (18446744069414584321, 7),
    (6, 0): (769, 5),
}
LARGE_PRIME = 18446744069414584321


def prime(p):
    if p == LARGE_PRIME:
        factors = {2: 32, 3: 1, 5: 1, 17: 1, 257: 1, 65537: 1}
        assert prod(k**e for k, e in factors.items()) == p - 1
        return all(prime(k) and any(pow(a, p - 1, p) == 1
                   and gcd(pow(a, (p - 1) // k, p) - 1, p) == 1
                   for a in range(2, 100)) for k in factors)
    if p < 2 or p % 2 == 0:
        return p == 2
    return all(p % n for n in range(3, isqrt(p) + 1, 2))


def check_marker(k, sign, path):
    assert all(p not in (2, 17, 53) and prime(p) for p in path)
    r = path[0]
    y = pow(2, k, r)
    assert (y * y + sign * y + 1) % r == 0
    assert all((p + 1) % c == 0 for p, c in zip(path, path[1:]))


def main():
    assert pow(-11, 8, 17) == 16
    assert pow(2, 26, 53) == 52 and pow(2, 4, 53) != 1
    for sign, phase, expected in ((1, 0, []), (-1, 1, [45])):
        roots = [a for a in range(phase, 52, 4)
                 if (pow(2, 2*a, 53) + sign*pow(2, a, 53) + 3) % 53 == 0]
        assert roots == expected
        assert all((2*a + 1) % 13 == 0 for a in roots)
    for h, path in PLUS.items():
        check_marker(3**h, 1, path)
        assert path[-1] in (3, 5) or path[-1] <= 31
    for (t, h), path in MINUS.items():
        check_marker(2**t * 3**h, -1, path)
        assert path[-1] in (3, 5) or path[-1] <= 97
    print('Verified both divided-root charge tests, 7 plus markers, and 10 minus markers.')


if __name__ == '__main__':
    main()
