"""Audit the recorded degree-22 slices, retaining every unresolved lift."""
import runpy
from collections import Counter
from math import gcd
from pathlib import Path

HERE = Path(__file__).parent
N = 22
shared = runpy.run_path(str(HERE / 'dec16-degree16.py'))
shared['lift_ranks'].__globals__['N'] = N
files = [file for file in sorted(HERE.glob('dec16-degree22-d*.log'))
         if '-shard' not in file.name]
expected = set(range(4, 4*N//3 + 1, 2))
counts, pairs, totals = {}, {}, []
for file in files:
    assert file.is_file(), file
    for line in file.read_text().splitlines():
        task, *row = line.split()
        if task == 'count':
            n, d, count = map(int, row)
            assert n == N and d in expected
            counts[d] = counts.get(d, 0) + count
        elif task == 'pair':
            n, d = map(int, row[:2])
            assert n == N and d in expected
            pairs.setdefault(d, []).append(tuple(row[2:]))
        else:
            assert task == 'total' and int(row[0]) == N
            totals.append(int(row[1]))
assert pairs.keys() <= counts.keys()
unresolved = []
for d, count in sorted(counts.items()):
    candidates = pairs.get(d, [])
    assert count == len(candidates) == len(set(candidates)), (d, count, len(candidates))
    kinds = Counter()
    for a, b in candidates:
        f, g = map(shared['parse_poly'], (a, b))
        assert len(g) == d + 1
        columns, rank, augmented = shared['lift_ranks'](f, g)
        period = shared['support_period'](f, g)
        if rank < columns:
            kind = 'singular, higher lift required'
        elif augmented > rank:
            kind = 'inconsistent ramified lift'
        elif gcd(N, gcd(2*N, period)) > 1:
            kind = 'imprimitive'
        elif f == f[::-1] and g == g[::-1]:
            kind = 'even-degree reflection'
        else:
            kind = 'unresolved'
        if kind == 'unresolved':
            unresolved.append((d, a, b))
        kinds[kind] += 1
        print(f'd={d} rank={rank}/{columns} augmented={augmented} period={period} {kind}')
    print(f'd={d} enumerated={count} classification={dict(kinds)}')
print('d=4 handled by dec16-quartic-ramified.py')
print('residual enumeration pending', sorted(expected - counts.keys() - {4}))
print('unresolved pairs', len(unresolved))
