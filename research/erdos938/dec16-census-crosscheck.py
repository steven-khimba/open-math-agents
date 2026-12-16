"""Independently verify newly imported interval claims in the public census."""
import csv
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
import re
import sys
from sympy import factorint

ROOT = Path(__file__).resolve().parent
LIMIT = 10**19
CENSUS_SHA256 = 'b617ae0e726745a85183ee50da88ab3c06ca93a4511c71a2daa9b939b3be274a'


def root(value, exponent):
    estimate = int(value ** (1 / exponent))
    while (estimate + 1) ** exponent <= value:
        estimate += 1
    while estimate ** exponent > value:
        estimate -= 1
    return estimate


@lru_cache(None)
def certified_factors(value):
    factors = factorint(value)
    assert prod(p ** e for p, e in factors.items()) == value
    return factors


def powerful(value):
    return all(e >= 2 for e in certified_factors(value).values())


def square_count(row):
    return sum(isqrt(n)**2 == n for n in row)


def descend(row):
    g = gcd(*row)
    primitive = tuple(n // g for n in row)
    simple = {p for n in primitive
              for p, e in certified_factors(n).items() if e == 1}
    valuations = certified_factors(g)
    h = prod(p ** (3 if valuations.get(p) == 3 else 2) for p in simple)
    assert g % h == 0 and powerful(g // h)
    return tuple(n*h for n in primitive)


def interior(a, c):
    """For x^2*y^3<c at least one of x,y is at most floor((c-1)^(1/5))."""
    bound = root(c - 1, 5)
    found = set()
    for y in range(1, bound + 1):
        cube = y**3
        for x in range(isqrt(a // cube) + 1, isqrt((c - 1) // cube) + 1):
            found.add(x * x * cube)
    for x in range(1, bound + 1):
        square = x*x
        lower = max(bound + 1, root(a // square, 3) + 1)
        for y in range(lower, root((c - 1) // square, 3) + 1):
            found.add(square * y**3)
    return found


def main():
    data = Path(sys.argv[1]).read_bytes()
    assert sha256(data).hexdigest() == CENSUS_SHA256
    rows = [tuple(map(int, hit)) for hit in re.findall(
        rb'^AP3 #\d+: (\d+) (\d+) (\d+)', data, re.MULTILINE)]
    assert len(rows) == len(set(rows)) == 346
    with (ROOT / 'rays.csv').open() as stream:
        known = {(int(r['first']), int(r['middle']), int(r['last']))
                 for r in csv.DictReader(stream) if int(r['last']) <= LIMIT}
    assert known <= set(rows)
    new = set(rows) - known
    histogram = Counter()
    descent_counts = Counter()
    terminals = set()
    ratios = set()
    for a,b,c in rows:
        assert 0 < a < b < c <= LIMIT and a+c==2*b
        if (a,b,c) in new:
            assert all(powerful(n) for n in (a,b,c))
            assert interior(a,c) == {b}, (a,b,c)
        squares = square_count((a,b,c))
        histogram[squares] += 1
        terminal = descend((a,b,c))
        assert terminal in rows
        terminals.add(terminal)
        descent_counts[squares,square_count(terminal)] += 1
        g=gcd(a,gcd(b,c))
        ratios.add((a//g,(b-a)//g))
    print(len(known), 'confirmed rays already checked locally')
    print(len(new), 'new exact intervals independently checked')
    print('square counts', dict(sorted(histogram.items())))
    print('primitive ratios', len(ratios))
    print('descent transitions', dict(sorted(descent_counts.items())))
    print('terminal square counts', dict(sorted(Counter(map(square_count,terminals)).items())))
    for terminal in sorted(terminals):
        if square_count(terminal) == 0:
            print('squareless terminal', *terminal)
    print('first squareless', min(row for row in rows
                                  if all(isqrt(x)**2!=x for x in row)))


if __name__ == '__main__':
    main()
