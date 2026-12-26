"""Finite controls for the path covering argument in SeedSieve.md."""
from math import prod
from collections import Counter
from sympy import factorint, primerange, n_order

assert __debug__
def factors(x):
    fac={int(q):v for q,v in factorint(x).items()}
    assert prod(q**v for q,v in fac.items())==x
    return fac

def witnesses(mode,p):
    if mode==1:
        if p%3!=2:return []
        quotients=[(2**p+1)//3]
    else:
        if p%8 not in (5,7) or p==5:return []
        quotients=[]
        for s in (-1,1):
            c=-1 if p%8==5 else 1
            q,r=divmod(2**p+1+s*2**((p+1)//2),3+2*c*s)
            assert not r
            quotients.append(q)
    roots=[]
    for q in quotients:
        assert q%3==2
        r=min(r for r,v in factors(q).items() if r%3==2 and v%2)
        assert r>5 and n_order(2,r)==2*mode*p and r>p
        roots.append(r)
    return roots

def cover(fac,table):
    edges={}
    for p in fac:
        for r in table.get(p,()):
            if r in fac:
                edges[p]=r
                break
    assert len(set(edges.values()))==len(edges)
    used=set()
    blocks=[]
    for start in edges.keys()-set(edges.values()):
        path=[start]
        while path[-1] in edges:path.append(edges[path[-1]])
        while path:
            k=3 if len(path)==3 else 2
            block=path[:k]
            assert len(block)==k and used.isdisjoint(block)
            used.update(block)
            blocks.append(prod(q**fac[q] for q in block))
            path=path[k:]
    assert used==set(edges)|set(edges.values())
    return prod(blocks),used

for mode in (1,2):
    table={p:witnesses(mode,p) for p in primerange(3,120)}
    targets=[r for roots in table.values() for r in roots]
    assert len(set(targets))==len(targets)
    # Include examples with long paths and repeated prime factors.
    cases=set(range(1,10001,2))
    for p in table:
        path=[p]
        while table.get(path[-1]):path.append(table[path[-1]][0])
        cases.update((prod(path),prod(path)**2))
    counts=Counter()
    for m in sorted(cases):
        fac=factors(m)
        b,used=cover(fac,table)
        assert m%b==0
        exits=[r for p in fac for r in table.get(p,()) if r not in fac]
        clean=[p for p in fac if table.get(p) and p not in used]
        assert len(exits)>=mode*len(clean)
        assert {p for p in fac if (m//b)%p==0}==set(fac)-used
        for r in exits:
            # Only the parity of the valuation is needed.
            power=r
            v=0
            while pow(2,mode*m,power)==power-1:
                v+=1
                power*=r
            assert v%2==1
        counts[len(used)]+=1
    print('mode',mode,'witnesses',len(targets),'cases',len(cases),
          'vertices covered',sorted(counts.items()))
print('Finite tests use only source primes below 120.')
