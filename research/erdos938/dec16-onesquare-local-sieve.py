"""Exact audit for the local one-square sieve on triples.csv.

Every powerful number has the unique form r^2*u^3 with u squarefree.  This
checks the complete interval and the residue conditions proved in the paired
markdown note.  sympy is used only for rapid exact factorisation.
"""
import csv
from math import isqrt, prod
from pathlib import Path

from sympy import factorint

HERE = Path(__file__).resolve().parent


def cbrt(n):
    r = round(n ** (1 / 3))
    while (r + 1) ** 3 <= n:
        r += 1
    while r**3 > n:
        r -= 1
    return r


def squarefree(limit):
    out = [True] * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        for n in range(p * p, limit + 1, p * p):
            out[n] = False
    return out


def core(n):
    return prod(p for p, e in factorint(n).items() if e % 2)


def square(n):
    return isqrt(n) ** 2 == n


def interval(lo, hi, sf):
    out = set()
    for v in range(1, cbrt(hi) + 1):
        if not sf[v]:
            continue
        v3 = v**3
        r = isqrt(lo // v3)
        for u in range(max(1, r - 1), r + 4):
            n = u * u * v3
            if lo <= n <= hi:
                out.add(n)
    return sorted(out)


def residue_one(x, p):
    assert p > 2 and x % p
    return pow(x, (p - 1) // 2, p) == 1


def v2(n):
    answer = 0
    while n % 2 == 0:
        n //= 2
        answer += 1
    return answer


def sieve(a, b, c):
    place = [square(n) for n in (a, b, c)].index(True)
    non_squares = [i for i in range(3) if i != place]
    u, v = core((a, b, c)[non_squares[0]]), core((a, b, c)[non_squares[1]])
    assert u > 1 and v > 1
    targets = ((-v, 2 * u), (2 * v, 2 * u), (2 * v, -u))[place]
    for p in factorint(u):
        if p > 2 and v % p:
            assert residue_one(targets[0], p), (a, b, c, place, u, v, p)
    for p in factorint(v):
        if p > 2 and u % p:
            assert residue_one(targets[1], p), (a, b, c, place, u, v, p)
    if place == 1:
        va, vb, vc = v2(a), v2(b), v2(c)
        if u % 2 == 0 and v % 2:
            assert va == vb + 1 < vc
        elif u % 2 and v % 2 == 0:
            assert vc == vb + 1 < va
        elif u % 2 and v % 2:
            assert va == vc < vb + 1
        for p in set(factorint(u)).intersection(factorint(v)):
            if p > 2:
                assert residue_one(-(u // p) * (v // p), p), (a, b, c, u, v, p)


def main():
    rows = [tuple(map(int, x)) for x in csv.reader((HERE / 'triples.csv').open())]
    assert len(rows) == 31
    sf = squarefree(cbrt(max(c for _, _, c, _ in rows)))
    locations = [0, 0, 0]
    for a, b, c, d in rows:
        assert a < b < c and b - a == d == c - b
        assert interval(a, c, sf) == [a, b, c]
        place = [square(n) for n in (a, b, c)]
        assert sum(place) == 1
        locations[place.index(True)] += 1
        sieve(a, b, c)
    assert locations == [4, 18, 9]
    print(f'verified {len(rows)} complete intervals; square locations first/middle/last = {locations}')
    print('all applicable odd core primes satisfy the local quadratic-residue sieve')


if __name__ == '__main__':
    main()
