"""Finite consistency tests for PowerPaths.md. Requires SymPy."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod

from sympy import factorint, primerange

if not __debug__:
    raise RuntimeError("Enable assertions")

counts = Counter()
for r in primerange(2, 200):
    for k in (1, 2, 4, 8, 16, 32, 64):
        m = r
        while m <= 8192:
            roots = [i for i in range(m) if pow(i, k, m) == m - 1]
            assert len(roots) <= k
            if r > 2:
                assert len(roots) == (k if (r - 1) % (2 * k) == 0 else 0)
            elif k > 1 and m >= 4:
                assert not roots
            counts["root moduli"] += 1
            m *= r

# First copies, using a common smaller power of two as the degree.
for D in (2, 4, 8):
    columns = defaultdict(set)
    for q in primerange(3, 55):
        for k in (D, 2 * D):
            z = q ** (k // D)
            for r in factorint(q**k + 1):
                if z >= r:
                    continue
                assert pow(z, D, r) == r - 1
                columns[r].add(z)
                assert len(columns[r]) <= D
                counts["first copies"] += 1

# Test the spacing contradiction directly on shared odd prime powers.
for U in (3, 6, 12, 24, 48, 96):
    columns = defaultdict(list)
    for q in primerange(U, 2 * U):
        for k in (1, 2, 4, 8, 16):
            for r, e in factorint(q**k + 1).items():
                if r != 2:
                    columns[r].append((k, q, e))
    for r, col in columns.items():
        for (k, q, f), (l, p, g) in combinations(sorted(col), 2):
            assert q != p
            M = r ** min(f, g)
            x, y = q, p ** (l // k)
            assert pow(x, k, M) == pow(y, k, M) == M - 1
            m = isqrt(2 * k)
            values = {x**i * y**j for i in range(m + 1) for j in range(m + 1)}
            assert len(values) == (m + 1) ** 2 > 2 * k
            residues = {v % M for v in values}
            assert len(residues) <= 2 * k and max(values) >= M
            assert all(pow(v, 2 * k, M) == 1 for v in residues)
            counts["shared powers"] += 1

# Actual shifted-prime factors, artificial recipient exponents. Check the
# proof's local alternatives for every starting row, including collisions.
for X in (500, 2000, 8000, 32000):
    sources = list(primerange(X, 2 * X))
    incoming = defaultdict(set)
    for p in sources:
        for q in factorint(p + 1):
            if 5 <= q <= 149:
                incoming[q].add(p)
    for cap in (4, 8, 16, 32):
        for shift in range(4):
            load = defaultdict(F)
            assigned = {}
            factors = {}
            for q in sorted(incoming):
                e = 1 + (len(incoming[q]) + shift) % 7
                k = e & -e
                factors[q] = set(factorint(q**k + 1)) - {2}
                assert (q**e + 1) % (q**k + 1) == 0
                for r in sorted(factors[q]):
                    if load[r] < F(1, cap):
                        assigned[q] = r
                        load[r] += F(1, q)
                        break
            sat = {r for r in load if load[r] >= F(1, cap)}
            H = sum(F(1, q) for q in incoming)
            assert len(sat) <= cap * H
            for q in incoming.keys() - assigned.keys():
                assert factors[q] <= sat
                counts["failed assignments"] += 1
            collisions = {
                pair
                for pair in combinations(assigned, 2)
                if {pair[0], assigned[pair[0]]} & {pair[1], assigned[pair[1]]}
            }
            pair_weight = sum(F(1, u * v) for u, v in collisions)
            max_load = F(1, cap) + F(1, min(incoming))
            assert pair_weight <= 2 * H * max_load
            counts["pair conflicts"] += len(collisions)
            for width in (2, 3):
                used = set()
                winners = []
                small = set()
                for p in sources:
                    qs = [q for q in assigned if (p + 1) % q == 0]
                    if len(qs) < width:
                        continue
                    if any(pair in collisions for pair in combinations(qs, 2)):
                        continue
                    d = prod(qs[:width])
                    common = set.intersection(*(incoming[q] for q in qs[:width]))
                    assert common == {z for z in sources if (z + 1) % d == 0}
                    if len(common) < 3:
                        small.add(p)
                        continue
                    core = set(qs[:width]) | {assigned[q] for q in qs[:width]}
                    assert len(core) == 2 * width
                    if core.isdisjoint(used):
                        used.update(core)
                        winners.append((core, common))
                counts["groups"] += len(winners)
                counts["small supplier sets"] += len(small)
                counts["networks"] += 1
assert min(counts.values()) > 0 and counts["groups"] > 0
print(dict(counts))

# Elementary parameter checks for the dense-band and vanishing-tail corollaries.
from math import exp, log

for eps in [i / 1000 for i in range(1, 1001)]:
    alpha = eps**2 / 1000
    assert alpha * log(2 * exp(1) / alpha) < eps / 4
    for degree in (2 + 2 * eps, 2 + 4 * eps):
        # The minimum of exp(u)/(1+u)^degree occurs at u=degree-1.
        low = exp(degree - 1) / (degree**degree)
        for u in (0, 0.5, 1, 2, 3, 5, 8, 10, 20):
            assert exp(u) / (1 + u) ** degree >= low * (1 - 1e-12)
print("parameter checks", 1000, "epsilon values")
