"""Apply the one-square local sieve to the independent 10^19 AP3 census.

The census itself is an external finite input; unlike the companion 10^16
audit, this deliberately does not re-enumerate each interval.  It checks the
published AP arithmetic, square location, canonical cores, and every
applicable odd-prime residue condition.
"""
import argparse
import csv
import re
from math import gcd, isqrt, prod
from pathlib import Path

from sympy import factorint

HERE = Path(__file__).resolve().parent
LINE = re.compile(r'AP3 #(\d+): (\d+) (\d+) (\d+)  \(d = (\d+)\)')


def square(n):
    return isqrt(n) ** 2 == n


def core(n):
    return prod(p for p, exponent in factorint(n).items() if exponent % 2)


def residue_one(x, p):
    assert p > 2 and x % p
    return pow(x, (p - 1) // 2, p) == 1


def v2(n):
    answer = 0
    while n % 2 == 0:
        n //= 2
        answer += 1
    return answer


def sieve(first, middle, last):
    place = [square(n) for n in (first, middle, last)].index(True)
    non_squares = [i for i in range(3) if i != place]
    u, v = core((first, middle, last)[non_squares[0]]), core((first, middle, last)[non_squares[1]])
    assert u > 1 and v > 1
    targets = ((-v, 2 * u), (2 * v, 2 * u), (2 * v, -u))[place]
    checks = 0
    for p in factorint(u):
        if p > 2 and v % p:
            assert residue_one(targets[0], p), (first, middle, last, place, u, v, p)
            checks += 1
    for p in factorint(v):
        if p > 2 and u % p:
            assert residue_one(targets[1], p), (first, middle, last, place, u, v, p)
            checks += 1
    two_adic = None
    if place == 1:
        va, vb, vc = v2(first), v2(middle), v2(last)
        if u % 2 == 0 and v % 2:
            assert va == vb + 1 < vc
            two_adic = 'left even'
        elif u % 2 and v % 2 == 0:
            assert vc == vb + 1 < va
            two_adic = 'right even'
        elif u % 2 and v % 2:
            assert va == vc < vb + 1
            two_adic = 'both odd'
        else:
            two_adic = 'both even'
        for p in set(factorint(u)).intersection(factorint(v)):
            if p > 2:
                assert residue_one(-(u // p) * (v // p), p), (first, middle, last, u, v, p)
                checks += 1
    return place, checks, two_adic


def parse(census):
    rows = []
    for line in census.read_text().splitlines():
        match = LINE.fullmatch(line)
        if match:
            rows.append(tuple(map(int, match.groups())))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("census", type=Path, help="path to the published census_1e19.txt")
    rows = parse(parser.parse_args().census)
    assert len(rows) == 346 and rows[0][0] == 1 and rows[-1][0] == 346
    known_rays = {(int(r['u']), int(r['v'])) for r in csv.DictReader((HERE / 'rays.csv').open())}
    locations, zero_square, checks, rays = [0, 0, 0], 0, 0, {}
    two_adic = {'left even': 0, 'right even': 0, 'both odd': 0, 'both even': 0}
    for index, first, middle, last, gap in rows:
        assert first < middle < last and middle - first == gap == last - middle
        divisor = gcd(middle, gap)
        rays.setdefault((middle // divisor, gap // divisor), []).append(index)
        hits = [i for i, n in enumerate((first, middle, last)) if square(n)]
        if not hits:
            zero_square += 1
            continue
        assert len(hits) == 1
        place, local_checks, shape = sieve(first, middle, last)
        locations[place] += 1
        checks += local_checks
        if shape:
            two_adic[shape] += 1
    new_rays = sorted(set(rays).difference(known_rays))
    assert locations == [33, 169, 106] and zero_square == 38
    assert len(rays) == 16 and len(new_rays) == 6 and checks == 297
    print(f'parsed {len(rows)} AP3 rows; one-square positions first/middle/last = {locations}; squareless = {zero_square}')
    print(f'checked {checks} odd-prime local conditions over {sum(locations)} one-square rows')
    print(f'middle-square 2-adic core patterns: {two_adic}')
    print(f'primitive rays: {len(rays)} total, {len(new_rays)} absent from rays.csv: {new_rays}')


if __name__ == '__main__':
    main()
