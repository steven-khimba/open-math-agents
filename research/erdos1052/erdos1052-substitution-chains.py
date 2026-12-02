"""Enumerate all one-row refinements into two or three rows from five seeds."""

from collections import Counter, deque
from fractions import Fraction
from functools import cache
from math import isqrt, prod
from subprocess import run

from sympy import factorint, isprime, perfect_power


SEEDS = (6, 60, 90, 87360, 146361946186458562560000)
PRIMES = set()


def certified_factors(n):
    factors = {int(p): int(e) for p, e in factorint(n).items()}
    assert prod(p**e for p, e in factors.items()) == n
    PRIMES.update(factors)
    return factors


@cache
def odd_row(value):
    if value < 3 or value % 2 == 0:
        return None
    power = perfect_power(value)
    base, exponent = map(int, power) if power else (value, 1)
    if not isprime(base):
        return None
    PRIMES.add(base)
    return base, exponent


def factor_pairs(n, d):
    # (d*y-n)(d*z-n)=n*(n+d). Here n,d are coprime.
    a = certified_factors(n)
    b = certified_factors(n+d)
    assert a.keys().isdisjoint(b)
    # Generate the divisors from the factorisation that will be certified.
    ds = [1]
    for p, e in (a | b).items():
        ds = [v*p**k for v in ds for k in range(e+1)]
    product = n*(n+d)
    for u in ds:
        if u >= isqrt(product)+1 or (u+n)%d:
            continue
        v = product//u
        if u < v and (v+n)%d == 0:
            yield (u+n)//d, (v+n)//d


@cache
def refinements(p, e):
    found = set()
    for f in range(e+1, 4*e+5):
        ratio = Fraction(p**f+1, p**(f-e)-1)
        n, d = ratio.as_integer_ratio()
        values = [(n,)] if d == 1 else []
        values.extend(factor_pairs(n, d))
        for extra in values:
            rows = tuple(odd_row(v) for v in extra)
            if None in rows:
                continue
            bases = [p, *(q for q, _ in rows)]
            if len(set(bases)) == len(bases):
                replacement = ((p, f), *rows)
                assert prod(Fraction(q**i+1, q**i) for q, i in replacement) == Fraction(p**e+1, p**e)
                found.add(replacement)
    return sorted(found)



def row_at_six(value, forbidden):
    if value % 2 == 0:
        if value < 2 or value & (value-1) or 2 in forbidden:
            return None
        return 2, value.bit_length()-1
    row = odd_row(value)
    return row if row and row[0] not in forbidden else None


def four_rows_at_six():
    def enumerate_rows(ratio, chosen, forbidden, lower, count):
        if count == 2:
            excess = ratio-1
            for y, z in factor_pairs(excess.denominator, excess.numerator):
                if y < lower:
                    continue
                row_y = row_at_six(y, forbidden)
                if row_y:
                    row_z = row_at_six(z, forbidden | {row_y[0]})
                    if row_z:
                        yield (*chosen, row_y, row_z)
            return
        lower = max(lower, 1//(ratio-1)+1)
        upper = count*ratio//(ratio-1)-1
        for y in range(lower, upper+1):
            row = row_at_six(y, forbidden)
            if row:
                yield from enumerate_rows(ratio/Fraction(y+1,y), (*chosen, row),
                                          forbidden | {row[0]}, y+1, count-1)

    found = set()
    for p, other in ((2,3), (3,2)):
        ratio = Fraction(p+1,p)
        for rows in enumerate_rows(ratio, (), {other}, 2, 4):
            assert prod(Fraction(q**i+1, q**i) for q,i in rows) == ratio
            target = other*prod(q**i for q,i in rows)
            found.add((p,target,rows))
    return found

def replay():
    queue = deque(SEEDS)
    seen = set()
    edges = set()
    inspections = Counter()
    while queue:
        n = queue.popleft()
        if n in seen:
            continue
        seen.add(n)
        rows = certified_factors(n)
        assert prod(p**e+1 for p, e in rows.items()) == 2*n
        for p, e in rows.items():
            for replacement in refinements(p, e):
                size = len(replacement)
                inspections[size] += 1
                if any(q in rows for q, _ in replacement[1:]):
                    continue
                target = n // p**e * prod(q**i for q, i in replacement)
                assert target > n
                edges.add((n, target, p, replacement))
                queue.append(target)
    old_certificates = len(PRIMES)
    four = four_rows_at_six()
    assert four == {(2, 87360, ((5,1), (7,1), (13,1), (2,6)))}
    ordered = sorted(PRIMES)
    cert = run(['gp','-fq'], input=f'v={ordered};print(sum(i=1,#v,isprime(v[i])))\n',
               text=True, capture_output=True, check=True)
    assert not cert.stderr.strip() and int(cert.stdout.strip()) == len(ordered)
    expected = {(6,60), (6,90), (60,87360)}
    assert {(n, target) for n, target, _, _ in edges} == expected
    assert len(edges) == 3 and seen == set(SEEDS) and inspections == {2:9, 3:13}
    for edge in sorted(edges):
        print(edge)
    print('Visited', len(seen), 'numbers;', inspections[2], 'two-row and', inspections[3],
          'three-row candidate refinements before conflicts;', old_certificates, 'prime certificates.')
    print('Four-row results from 6:', sorted(four), '; total certified primes:', len(ordered))
    return edges


if __name__ == '__main__':
    replay()
