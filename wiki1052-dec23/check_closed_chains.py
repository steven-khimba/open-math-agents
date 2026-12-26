"""Finite controls for ClosedChains.md. Python 3 and SymPy, assertions enabled."""
from ast import Assign, parse, literal_eval
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import prod
from pathlib import Path
from sympy import divisors, factorint, n_order, totient
if not __debug__: raise RuntimeError("Enable assertions")
stats = Counter()

# Dyadic deficits. Equal exponents may occur on different unary paths.
for j in range(1,9):
    for exps in combinations_with_replacement(range(1,12),j):
        z=2**11-sum(2**(11-e) for e in exps)
        if z>0:
            assert z*2**j>=2**11
            stats["positive deficits"]+=1
            if z*2**j==2**11: stats["sharp deficits"]+=1

# Test symmetry, moments and tail counts with integer weights,
# including lopsided distributions. Use twice the centred variable.
for w in range(1,5):
    for exps in product(range(1,6),repeat=w):
        for weights in [(1,)*w,(1,3,7,70)[:w]]:
            vals=[sum(b*(2*x-e) for x,e,b in zip(row,exps,weights))
                  for row in product(*(range(e+1) for e in exps))]
            T=len(vals)
            U=sum(z*z for z in vals)
            V=sum(z**4 for z in vals)
            assert 3*U==T*sum(e*(e+2)*b*b for e,b in zip(exps,weights))
            assert T*V<=3*U**2
            assert 32*sum(z>0 and 4*z*z*T>=U for z in vals)>=3*T
            assert 2*sum(sum(x>0 for x in row)%2==0 for row in
                         product(*(range(e+1) for e in exps)))==T+prod(1-e for e in exps)
            stats["weighted divisor boxes"]+=1

known=literal_eval(next(x.value for x in parse(Path('check_height.py').read_text()).body
                        if isinstance(x,Assign) and x.targets[0].id=='known'))
for f in known:
    a=f[2]
    k=a & -a
    m=a//k
    Y=2**a+1
    X={p:p**e for p,e in f.items()}
    incoming={p:{v for v in f if (X[v]+1)%p==0} for p in f if p!=2}
    split={p for p,v in incoming.items() if len(v)>1}
    seeds=incoming.keys() & set(factorint(Y))
    trees={}
    touched=set()
    for p in seeds:
        if p in split:
            touched.add(p)
            continue
        tree=set()
        todo=[p]
        while todo:
            v=todo.pop()
            assert v not in tree
            tree.add(v)
            for q in incoming:
                if v not in incoming[q]: continue
                if q in split:
                    touched.add(p)
                else:
                    assert (X[v]+1)%X[q]==0 and X[q]<X[v]
                    todo.append(q)
        trees[p]=tree
    assert len(set().union(*trees.values()))==sum(map(len,trees.values()))
    ds=divisors(m)
    F={}
    for d in ds:
        F[d]=(2**(k*d)+1)//prod(F[i] for i in divisors(d) if i<d)
        if d==1: continue
        roots={p for p in seeds if n_order(2**k,p)==2*d}
        if roots & touched: continue
        H=prod(X[p] for p in roots)
        if H!=F[d]: continue
        G=set().union(*(trees[p] for p in roots))
        A=prod(Q(X[v]+1,X[v]) for v in G)
        S=sum(((X[v]+1)&-(X[v]+1)).bit_length()-1 for v in G)
        assert A==Q(2**S,H)
        stats['untouched uncorrected noninitial layers']+=1
        if len(factorint(d))%2:
            assert S==k*int(totient(d))
    stats['examples']+=1
    stats['touched seeds']+=len(touched)
    stats['seeds']+=len(seeds)

# Independent cyclotomic decomposition and copy accounting at small scales.
for a in range(1,101):
    k=a & -a
    m=a//k
    fs=factorint(2**a+1)
    F={}
    first={p:int(n_order(2**k,p))//2 for p in fs}
    for d in divisors(m):
        F[d]=(2**(k*d)+1)//prod(F[i] for i in divisors(d) if i<d)
        H=prod(p**e for p,e in fs.items() if first[p]==d)
        gain=prod(p**factorint(m).get(p,0) for p in fs if first[p]==d)
        loss=prod(p for p in fs if d>first[p] and d%first[p]==0
                  and set(factorint(d//first[p]))=={p})
        assert F[d]*gain==H*loss
        if len(factorint(d))%2==0:
            assert 2**(k*int(totient(d)))<F[d] and 2*F[d]<=3*2**(k*int(totient(d)))
        stats['layer comparisons']+=1
        stats['layers moving copies']+=int(H!=F[d])
for b in range(23):
    k=1<<b
    base=(1<<k)+1
    # Compute each residue by folding the high bit at 2^k = -1.
    C=1<<(k-1)
    for j in range(1,14,2):
        z=(-1)**j
        assert -C*(z-1)+1==base
        stats["first binary factor tests"]+=1
print(dict(stats))
