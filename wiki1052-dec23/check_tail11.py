"""Check the pruning identities, cycle handling and payment accounting."""
from itertools import product
from sympy import factorint
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def check(parent, marked):
    active = set(marked)
    while True:
        old = len(active)
        active.update({parent[i] for i in active})
        if len(active) == old:
            break
    kids = {v: [] for v in active}
    for v in active:
        kids[parent[v]].append(v)
    sinks = {v for v in active if not kids[v]}
    branches = {v for v in active if len(kids[v]) > 1}
    assert sinks <= marked
    assert len(sinks) == sum(len(kids[v])-1 for v in branches)
    remaining = active - sinks - branches
    starts = [v for v in remaining if parent[v] not in remaining]
    assert len(starts) <= 2*len(sinks)
    cycles = triples = 0
    while remaining:
        cycle = not starts
        v = min(remaining) if cycle else starts.pop()
        count = 0
        while v in remaining:
            remaining.remove(v)
            count += v in marked
            v, = kids[v]
        if cycle:
            assert count > 0
            cycles += 1
        triples += max(int(cycle), count//3)
    assert len(marked) <= 6*len(sinks)+5*triples
    return cycles, len(branches)


cases = cycles = branches = 0
for n in range(2, 7):
    for parent in product(*[[i for i in range(n) if i != j] for j in range(n)]):
        for mask in range(1, 1 << n):
            c, b = check(parent, {i for i in range(n) if mask >> i & 1})
            cases += 1
            cycles += c
            branches += b
print(cases, "marked graphs,", cycles, "surviving cycles,", branches, "branches")
choices = zeros = 0
for n in (6, 60, 90, 87360, 146361946186458562560000):
    f = factorint(n)
    v = list(f)
    X = [p**f[p] for p in v]
    assert prod(x+1 for x in X) == 2*n
    parts = [[q**factorint(x+1).get(q, 0) for q in v] for x in X]
    incoming = [[i for i, row in enumerate(parts) if row[j]>1] for j in range(len(v))]
    for parent in product(*incoming):
        for j, p in enumerate(v):
            kept = parts[parent[j]][j]
            other = prod(row[j] for i, row in enumerate(parts) if i != parent[j])
            assert kept*other == X[j]*(2 if p == 2 else 1)
            assert prod(parts[j]) == X[j]+1
            if p==2 and kept==X[j] and kept==X[parent[j]]+1:
                zeros += 1
                assert f[v[parent[j]]] == 1
                assert parent[parent[j]] != j
        for threshold in X:
            check(parent, {i for i,p in enumerate(v) if f[p]>=2 and X[i]>=threshold})
        choices += 1
print(choices, "supplier selections on the five examples")

assert zeros
print(zeros,'zero-cost odd to binary steps')
