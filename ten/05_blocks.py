"""Exact extensions and replacements. Python 3, sympy."""
from math import gcd,prod
from functools import lru_cache
from itertools import combinations
from collections import Counter
from sympy import factorint, divisors, primerange
from fractions import Fraction
known=[6,60,90,87360,146361946186458562560000]
@lru_cache(None)
def fac(n):
    return {int(p):int(e) for p,e in factorint(n).items()}
@lru_cache(None)
def divs(n):return tuple(map(int,divisors(n)))
def abundance(rows):return prod(Fraction(x+1,x) for x in rows)
def odd(x):return x//(x&-x)
# Replace any block of the five examples. Select new repeated powers,
# then force the entire simple part by descending prime elimination.
def simple(a,rep):
    d=Counter(fac(2**a+1))
    for p,e in rep:d.update(fac(p**e+1))
    fixed=dict(rep)
    todo=[p for p in d if p>2 and p not in fixed]
    rows=[2**a]+[p**e for p,e in rep]
    while todo:
        q=max(todo);todo.remove(q)
        if d[q]!=1:return
        rows.append(q)
        for p,e in fac(q+1).items():
            if p>2 and p not in fixed and not d[p]:todo.append(p)
            d[p]+=e
    if d[2]==a+1 and all(d[p]==e for p,e in rep):
        assert abundance(rows)==2
        return prod(rows)
# Relaxation with composite odd rows. At each step choose an entire
# factor of the outstanding denominator; all solutions in this grammar
# are generated. No claim that all composite arrangements are acyclic.
def expand(D,A,used,path):
    stats['states']+=1
    if gcd(used,D)!=1:return
    if D==A==1:
        assert abundance(path)==target
        yield tuple(sorted(path))
        return
    if D>=A or A%2:return
    for x in divs(D)[1:]:
        t=(x+1)&-(x+1)
        if A%t:continue
        yield from expand(D//x*odd(x+1),A//t,used*x,path+[x])
if __name__=='__main__':
    r=Fraction(1)
    for k in range(1,1025):
        r*=Fraction(2**k+2,2**k+1)
        assert r==Fraction(2**(k+1),2**k+1)
    print('telescoping checked 1..1024')
    stats=Counter(); models=set()
    for n in [None]+known:
        a=0 if not n else fac(n)[2]
        for b in range(a+1,27):
            target=Fraction(2**(b+1),2**b+1) if not n else Fraction(2**b*(2**a+1),2**a*(2**b+1))
            for path in expand(target.denominator,target.numerator,n or 1,[]):
                models.add((n or 1,b,path))
    actual=[m for m in sorted(models) if all(len(fac(x))==1 for x in m[2])]
    print(stats,'distinct models',len(models),'true',actual)
    print('composite examples',sorted(models-set(actual))[-5:])
    assert {prod(path)*2**b for n,b,path in actual if n==1}=={6,60,87360}
    from pathlib import Path
    Path(__file__).with_name('05_models.txt').write_text(''.join(repr(x)+'\n' for x in sorted(models)))
    import sys
    if '--relaxed-only' in sys.argv:sys.exit()
    powers=[(int(p),e) for p in primerange(3,102) for e in range(2,20) if p**e<=10**7]
    results=set()
    for k in range(4):
        count=0
        for rep in combinations(powers,k):
            if len(dict(rep))<k:continue
            for a in range(1,61):
                count+=1
                n=simple(a,rep)
                if n:results.add(n)
        print(k,count,sorted(results),flush=True)
    assert set(known)<=results
    for i,n in enumerate(sorted(results)):
        for m in sorted(results)[i+1:]:
            a,b=fac(n)[2],fac(m)[2]
            if b<=a:continue
            U,V=({p**e for p,e in fac(z).items() if p!=2} for z in [n,m])
            assert abundance(V-U)/abundance(U-V)==Fraction(2**b*(2**a+1),2**a*(2**b+1))
            print(n,'->',m,'remove',sorted(U-V),'add',sorted(V-U))
