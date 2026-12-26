"""Finite controls for LayerRank.md. Run from this directory."""
from ast import parse, literal_eval, Assign
from fractions import Fraction as Q
from itertools import product
from math import prod, gcd
from pathlib import Path
from random import Random
from sympy import factorint, primerange

known = literal_eval(next(x.value for x in parse(Path('check_height.py').read_text()).body
                          if isinstance(x, Assign) and x.targets[0].id == 'known'))
counts = dict(layers=0, exceptions=0, discarded=0, cuts=0, private=0, signed=0)
def check(a, X=None):
    Y = 2**a+1
    seed = factorint(Y)
    # Synthetic systems keep full seed powers and assign every nonseed output
    # to the external set. No assertion of perfection on these systems.
    synthetic = X is None
    if synthetic:
        X = {p:p**e for p,e in seed.items()}
    incoming = {q:[p for p,x in {2:2**a,**X}.items() if (x+1)%q==0] for q in X}
    shared = {q for q in X if len(incoming[q])>1}
    if not synthetic:
        assert prod(x+1 for x in X.values())*Y == 2**(a+1)*prod(X.values())
    A = a&-a
    initial = 2**A+1
    seen = set()
    for l in sorted([p for p,k in factorint(a//A).items() for _ in range(k)],reverse=True):
        counts['layers']+=1
        g = A
        A *= l
        F = (2**A+1)//(2**g+1)
        delta = gcd(F,2**g+1)
        assert delta in (1,l) and initial%delta==0
        counts['exceptions']+=int(delta>1)
        roots = set(factorint(F//delta))
        assert prod(p**seed[p] for p in roots)*delta==F
        if roots&shared:
            counts['discarded']+=1
            continue
        G = list(roots)
        for v in G:
            assert v not in seen and initial%v and v not in shared
            seen.add(v)
            G.extend(q for q in X if incoming[q]==[v])
        assert prod(X[p] for p in roots)*delta==F
        for k in range(len(G)+1):
            counts['cuts']+=1
            P = set(sorted(G,key=X.get)[:k])
            U = set(G)-P
            H = prod(X[v] for v in P if v in roots or incoming[v][0] in U)
            assert (H>1)==bool(P) and gcd(H,initial)==1
            counts['private']+=int(H>1)
            outgoing,rem = divmod(prod(X[v]+1 for v in U),prod(X[q] for q in set(G)-roots if incoming[q][0] in U))
            assert not rem
            for q in seen:
                assert outgoing%q
            ratio = prod(Q(X[v]+1,X[v]) for v in U)*Q(F,2**(A-g))
            assert ratio==Q(outgoing*delta*H,2**(A-g))
    assert A==a
for f in known:
    check(f[2],{p:p**e for p,e in f.items() if p!=2})
for a in range(1,121):
    check(a)
rng=Random(1052)
primes=list(primerange(11,100))
for _ in range(100):
    vectors=[(rng.randrange(-3,4),rng.randrange(4)) for i in range(12)]
    ratios=[Q(2)**s*3**e*primes[i]*rng.choice([1,5,7]) for i,(s,e) in enumerate(vectors)]
    table={}
    for bits in product(range(2),repeat=len(vectors)):
        point=tuple(sum(b*v[j] for b,v in zip(bits,vectors)) for j in range(2))
        if point in table:
            c=[b-d for b,d in zip(bits,table[point])]
            val=prod(v**u for v,u in zip(ratios,c))
            assert val!=1 and gcd(6,val.numerator*val.denominator)==1
            assert max(val.numerator,val.denominator)<=prod(7*p for p,u in zip(primes,c) if u)
            counts['signed']+=1
            break
        table[point]=bits
    else:
        raise AssertionError('missing relation')
print(counts)
