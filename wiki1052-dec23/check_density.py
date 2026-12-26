"""Finite exact checks. These do not posit any new unitary perfect numbers."""
from fractions import Fraction as F
from math import prod
from pathlib import Path
import ast
known=ast.literal_eval(next(x.value for x in ast.parse(
    Path(__file__).with_name('check_height.py').read_text()).body
    if isinstance(x,ast.Assign) and x.targets[0].id=='known'))

def two(x):
    return x&-x

def part(x,p):
    ans=1
    while x%p==0:
        ans*=p
        x//=p
    return ans

cuts=0
for e in known:
    a=e[2]
    Y=2**a+1
    X={p:p**i for p,i in e.items() if p!=2}
    S={p for p in X if Y%p==0}
    T=X.keys()-S
    V=prod(X[r] for r in S)//Y
    H=prod((X[q]+1)//two(X[q]+1) for q in T)
    A=prod(F(X[r]+1,X[r]) for r in S)
    n=2**a*prod(X.values())
    assert Y*prod(x+1 for x in X.values())==2*n
    assert F(n,8**a)==F(V,prod(two(X[r]+1) for r in S))*F(Y,2**a)**2*A*H
    for mask in range(1,2**len(X)):
        U={p for i,p in enumerate(X) if mask>>i&1}
        R=F(1,2)*prod(F(X[p]+1,X[p]) for p in U)
        outgoing=Y*prod(X[p]+1 for p in X.keys()-U)
        assert R.denominator==prod(part(outgoing,q) for q in U)
        cuts+=1
print(len(known),'size identities and',cuts,'cut denominators')

# Upper envelope min(x,1/x) for f, exact rational summation.
tests=0
for J in (1,3,1025,2**60+1):
    for k in range(0,320,3):
        z=2**k+1
        args=[F(d*z,J<<d) for d in range(32,321)]
        assert all(3*y<=2*x for x,y in zip(args,args[1:]))
        assert sum(min(x,1/x) for x in args)<=6
        tests+=1
print(tests,'scale sums checked')

# Count the multi-indices and find a permitted shift for synthetic dyadic rows.
models=vectors=0
for d in (32,40,48,64):
    for J in (4,13,257):
        B=J<<d
        for offset in (0,1,7):
            ts=[(i*B+d-1)//d+offset for i in (1,2,4,8)]
            assert sum(F(1,2**i) for i in (1,2,4,8))<F(d,16)
            sums=[0]
            for t in ts:
                sums=[s+t*j for s in sums for j in range((B//2-s)//t+1)]
            assert len(sums)<=2**(5*d//8)
            S=ts[0]-1
            L=(d+1)*J+d+3
            j=0
            for v in sorted(sums):
                if 0<v-S-j<=L:
                    j=v-S
            assert 0<j<=B//8 and all(not 0<v-S-j<=L for v in sums)
            models+=1
            vectors+=len(sums)
print(models,'synthetic shifts,',vectors,'vectors checked')
