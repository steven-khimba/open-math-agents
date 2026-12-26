"""Finite tests of the combinatorial part of Feedback.md on exact integer flows.
No synthetic input is treated as a unitary perfect number."""
import random
from collections import Counter
import networkx as nx

rng = random.Random(1052)
stats = Counter()

def trial(n, threshold, K):
    # Use integer target labels in place of log q. Add paths to supply
    # positive loss at every vertex, then superpose closed circulations.
    labels = [rng.choice([1, 2, 4, 8, 16, 32, 64]) for _ in range(n)]
    flow = Counter()
    sources = [rng.randrange(1, 50) for _ in range(n)]
    for _ in range(rng.randint(1, 2*n)):
        path = rng.sample(range(n), rng.randint(2, n))
        amount = max(labels[p] for p in path)*rng.randint(1, 5)
        if rng.randrange(3) == 0:
            sources[path[0]] += amount
        else:
            path.append(path[0])
        for e in zip(path, path[1:]):
            flow[e] += amount
    g = nx.DiGraph()
    g.add_nodes_from(range(n))
    ins = sources.copy()
    H = sources.copy()
    for (p,q),w in flow.items():
        assert w % labels[q] == 0
        H[q] += w
        if w > threshold:
            g.add_edge(p,q)
        else:
            ins[q] += w
    for p in g:
        assert sum(flow[p,q] for q in g) < H[p]
    def incoming(S):
        return sum(ins[p] for p in S)+sum(flow[p,q] for p,q in g.edges if q in S and p not in S)
    def rank(S):
        return g.subgraph(S).number_of_edges()-len(S)+1
    for C in nx.strongly_connected_components(g):
        B = sum(ins)
        t = max(C,key=lambda p:(H[p], p))
        S = C
        seen = set()
        layers = 0
        while len(S)>1:
            assert incoming(S)<=B
            cross = [(p,q) for p,q in g.subgraph(C).edges if (p in S)!=(q in S)]
            current = {q for p,q in cross if flow[p,q] < K*labels[q]}
            assert sum(labels[q] for q in current-seen)<=2*B
            if current-seen:
                stats['exposures'] += 1
            seen |= current
            v = min(S,key=lambda p:(H[p], p))
            assert v!=t
            T = next(c for c in nx.strongly_connected_components(g.subgraph(S-{v})) if t in c)
            assert rank(T)<rank(S)
            assert incoming(T)<=incoming(S)+H[v]
            B += H[v]
            S=T
            layers+=1
        assert incoming(S)==H[t]<=B
        assert layers<=min(rank(C),len(C)-1)
        stats['layers']+=layers
        stats['components']+=1
        stats['max_depth']=max(stats['max_depth'],layers)

for i in range(1200):
    trial(rng.randrange(2,20),rng.choice([0,8,32,64,100,200]),rng.choice([2,4,8,16]))
print('1200 integer flow graphs',dict(stats))

# A maximally nested synthetic chain of fresh/nonfresh budgets.
# Integrality is unnecessary for this independent recurrence test.
from fractions import Fraction as F
from itertools import product
for d in range(11):
    for bits in product([0,1],repeat=d):
        u=F(13)
        R=F(9)
        alpha=F(1,17)
        for f in bits:
            R+=2*u*f
            u+=(alpha*u+R)
        b=sum(bits)+1
        assert u <= 22*(1+alpha)**d*3**sum(bits)*(1+F(d,b))**b
print('2047 recurrence patterns passed')
