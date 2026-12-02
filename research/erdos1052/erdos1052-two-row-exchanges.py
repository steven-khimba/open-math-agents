"""Exhaustive two-row exchanges at known seeds and a bounded smaller-row scan."""

from collections import deque
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod
from pathlib import Path
from runpy import run_path
from subprocess import run

from sympy import primerange

SPLITS = run_path(str(Path(__file__).with_name('erdos1052-substitution-chains.py')))
SEEDS = SPLITS['SEEDS']
FACTORS = SPLITS['certified_factors']
SMALLER_LIMIT = 10**10


def same_base_scan(limit):
    found = []
    power_count = 0
    for p in primerange(2, isqrt(limit)+1):
        u = p*p
        while u <= limit:
            power_count += 1
            plus_factors = FACTORS(u+1)
            jump = p
            while jump <= u:
                for q, multiplicity in plus_factors.items():
                    for t in range(1, multiplicity+1):
                        other_jump = q**t
                        if other_jump <= jump:
                            continue
                        numerator = jump*(u+1)*(other_jump-1)
                        denominator = other_jump*(jump-1)
                        quotient, remainder = divmod(numerator, denominator)
                        v = quotient-1
                        if remainder or v <= u:
                            continue
                        unit = v
                        while unit % q == 0:
                            unit //= q
                        if unit == 1:
                            assert Fraction(jump*u+1,jump-1) == Fraction(other_jump*v+1,other_jump-1)
                            found.append((u,v,jump,other_jump))
                jump *= p
            u *= p
    return power_count, found


def seed_neighbours():
    queue = deque(SEEDS)
    seen = set()
    edges = set()
    pair_count = 0
    while queue:
        original = queue.popleft()
        if original in seen:
            continue
        seen.add(original)
        bases = FACTORS(original)
        for p,q in combinations(bases, 2):
            pair_count += 1
            u,v = p**bases[p], q**bases[q]
            excess = Fraction(u+v+1, u*v)
            forbidden = set(bases)-{p,q}
            for y,z in SPLITS['factor_pairs'](excess.denominator, excess.numerator):
                if {y,z} == {u,v}:
                    continue
                left = SPLITS['row_at_six'](y, forbidden)
                if left is None:
                    continue
                right = SPLITS['row_at_six'](z, forbidden | {left[0]})
                if right is None:
                    continue
                target = original//(u*v)*y*z
                target_factors = FACTORS(target)
                assert prod(a**k+1 for a,k in target_factors.items()) == 2*target
                edges.add(tuple(sorted((original,target))))
                queue.append(target)
    return seen, edges, pair_count


def verify():
    seen, edges, count = seed_neighbours()
    assert seen == set(SEEDS) and edges == {(60,90)}
    total, same = same_base_scan(SMALLER_LIMIT)
    assert count == 83 and total == 10_084 and not same
    primes = sorted(SPLITS['PRIMES'])
    # Chunk the PARI input to keep each vector small.
    for i in range(0,len(primes),500):
        batch = primes[i:i+500]
        result = run(['gp','-fq'], input=f'v={batch};print(sum(i=1,#v,isprime(v[i])))\n',
                     text=True, capture_output=True, check=True)
        assert not result.stderr.strip() and int(result.stdout.strip()) == len(batch)
    print('Seed row pairs:', count, 'undirected exchanges:', sorted(edges))
    print('Repeated smaller low rows:', total, 'same-base matches:', same)
    print('Certified primes:', len(primes))


if __name__ == '__main__':
    verify()
