"""Enumerate recipient sets and compatible matchings in all five examples."""
from itertools import combinations
from math import gcd, prod
from fractions import Fraction
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")

def matchings(edges, chosen):
    if not edges:
        yield dict(chosen)
        return
    (x,y), *rest = edges
    yield from matchings(rest, chosen)
    if x not in chosen and y not in chosen.values():
        yield from matchings(rest, {**chosen, x:y})

for n in (6,60,90,87360,146361946186458562560000):
    r = [int(p**e) for p,e in factorint(n).items()]
    b, = [x for x in r if x%2==0]
    odd = set(r)-{b}
    w = {(x,y):gcd(x+1,y if y!=b else 2*b) for x in r for y in r}
    assert all(prod(w[x,y] for y in r)==x+1 for x in r)
    assert all(prod(w[x,y] for x in r)==(y if y!=b else 2*b) for y in r)
    cases = suffixes = cycles = 0
    best = len(odd)
    for h in range(len(odd)+1):
        for roots in combinations(sorted(odd),h):
            edges = [(x,y) for x in odd for y in odd-set(roots) if w[x,y]>1]
            for m in matchings(edges,{}):
                cases += 1
                E = prod(w[x,y] for x in r for y in odd-set(roots) if m.get(x)!=y)
                seen = set()
                for root in roots:
                    path = [root]
                    while path[-1] in m:
                        assert m[path[-1]] not in path
                        path.append(m[path[-1]])
                    assert seen.isdisjoint(path)
                    seen.update(path)
                    for i,x in enumerate(path):
                        suffixes += 1
                        off = prod(w[z,y] for z in path[i:] for y in r if m.get(z)!=y)
                        assert off <= 2*x*E
                W = odd-seen
                incoming = prod(w[x,y] for x in set(r)-W for y in W)
                outgoing = prod(w[x,y] for x in W for y in set(r)-W)
                assert E%incoming==0 and outgoing<=2*incoming
                assert Fraction(outgoing,incoming)==prod(Fraction(x+1,x) for x in W)
                if E==1 and not W:
                    best=min(best,h)
                for x in W:
                    z=x
                    for _ in W:
                        if z not in m:
                            break
                        z=m[z]
                    else:
                        cycles+=1
                        break
    print(n, 'cases', cases, 'suffixes', suffixes, 'with cycles',cycles,'min odd paths', best)
