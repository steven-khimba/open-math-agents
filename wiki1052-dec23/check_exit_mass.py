"""Exact controls for short trees. Synthetic roots do not assert perfection."""
from collections import Counter
from fractions import Fraction
from math import prod
from sympy import factorint, primerange
out=Counter()
if not __debug__: raise RuntimeError("Enable assertions")

def expand(q,k,stops):
    stack=[q**k+1]
    simple=set()
    paid=Counter()
    leaves=[]
    while stack:
        y=stack.pop()
        child=False
        for r,v in factorint(y).items():
            if r in stops or r==2 or r==q:
                paid[r]+=v
            else:
                if v!=1 or r in simple: return None
                simple.add(r)
                stack.append(r+1)
                child=True
        if not child: leaves.append(y)
    return simple,paid,leaves

def check(q,k,S,data):
    simple,paid,leaves=data
    assert q not in S
    j=q.bit_length()-1
    F=prod(p**e for p,e in paid.items())
    A=prod((Fraction(x+1,x) for x in simple),start=Fraction(1))
    assert F==(q**k+1)*A
    if A>=2: return
    U=prod(p**e for p,e in paid.items() if p!=q and p!=2 and p not in S)
    W=min(q,U)
    out["trees"]+=1
    if any(y%q for y in leaves):
        y=next(y for y in leaves if y%q)
        w=prod(r**e for r,e in factorint(y).items() if r!=2 and r not in S)
        assert U%w==0
        out["leaf labels"]+=1
    else:
        d=k-paid[q]
        V=F//q**paid[q]
        assert min(simple)>=q
        assert d>=1 and q**d<V<=(q+4*(len(simple)+1))**d
        out["all leaves return"]+=1
        if W==1: out["no external factor"]+=1
        else: out["return with external payment"]+=1
    assert 1<=W<=q
    if W<q: assert U==W
for q in primerange(3,400):
    for k in (1,2,4,8):
        for stops in (set(),{3,5,7,11,13,17,19,23,29,31},set(primerange(3,q))):
            data=expand(q,k,stops)
            if data is None: continue
            check(q,k,stops-{q},data)
            check(q,k,set(),data)
            simple,paid,leaves=data
            check(q,k,set(paid)-{q,2},data)
for n in [6,60,90,87360,146361946186458562560000]:
    fs=factorint(n)
    assert prod(r**e+1 for r,e in fs.items())==2*n
    stops={q for q,e in fs.items() if e>1 and q!=2}
    for q in stops:
        k=fs[q]&-fs[q]
        data=expand(q,k,stops)
        assert data is not None
        check(q,k,set(),data)
        out["actual roots"]+=1
assert out["all leaves return"] and out["no external factor"]
print(dict(out))
