"""Finite exact tests for the cancellation of rectangular products."""
from fractions import Fraction as F
from collections import Counter
from itertools import product,combinations
from random import Random
from math import prod
from sympy import primerange,factorint
if not __debug__:raise RuntimeError('Assertions required')
rng=Random(1052)
stats=Counter()
pool=list(primerange(19,500))
for s in (1,2,3,4):
    blocks=[[pool[10*i+2*j:10*i+2*j+2] for j in range(5)] for i in range(s)]
    for _ in range(6):
        indices={}
        for choice in product(*blocks):
            g=rng.choice([1,2,3,5,7,30,121,125])
            n=g*prod(rng.choice(pair) for pair in choice)
            assert n not in indices
            indices[n]=choice
            assert all(len(set(pair)&set(factorint(n)))==1 for pair in choice)
            stats['distinct indices']+=1
        kept=[]
        for n in sorted(indices):
            if not kept or n>=kept[-1]+10:kept.append(n)
        assert len(indices)<=10*len(kept)
        stats['spacing filters']+=1

# Test the independent arithmetic implications. No assertion that
# the arbitrary vectors and rationals arise from a perfect number.
for r in (1,2,3,4):
    for _ in range(100):
        vectors=[tuple(rng.randint(-2,2) for _ in range(r)) for _ in range(20)]
        seen={tuple([0]*r):0}
        for i,v in enumerate(vectors):
            shifted={tuple(a+b for a,b in zip(w,v)):m|(1<<i) for w,m in seen.items()}
            same=seen.keys() & shifted.keys()
            if same:break
            seen.update(shifted)
        assert same
        key=min(same)
        z=[((seen[key]>>j)&1)-((shifted[key]>>j)&1) for j in range(i+1)]
        assert any(z) and all(sum(c*v[j] for c,v in zip(z,vectors))==0 for j in range(r))
        atoms=[F(rng.randrange(1,100),rng.randrange(1,100)) for _ in z]
        B=prod(x**c for x,c in zip(atoms,z))
        assert max(B.numerator,B.denominator)<=100**sum(map(abs,z))
        if B!=1:assert abs(B-1)>=F(1,100**sum(map(abs,z)))
        h=z.index(next(c for c in z if c))
        mags=[F(rng.randint(1,6),3*2**(10*j)) for j in range(len(z))]
        value=abs(sum(c*x for c,x in zip(z,mags)))
        assert 0<value<=F(3,2**(10*h))
        stats['vector cancellations']+=1
print(dict(stats))
