"""Finite tests of the local cancellation and the positive expansions."""
import ast
from fractions import Fraction as F
from itertools import product
from math import comb,prod
from pathlib import Path
known=ast.literal_eval(next(x.value for x in ast.parse(
    Path(__file__).with_name('check_height.py').read_text()).body
    if isinstance(x,ast.Assign) and x.targets[0].id=='known'))

def odd(x):
    return x//(x&-x)

def part(x,p):
    y=1
    while x%p==0:
        y*=p
        x//=p
    return y

partitions=closures=repeated=0
for e in known:
    a=e[2]
    X={p:p**i for p,i in e.items() if p!=2}
    h={p:odd(x+1) for p,x in X.items()}
    for mask in range(2**len(X)):
        S={p for i,p in enumerate(X) if mask>>i&1}
        T=X.keys()-S
        H=prod(h[q] for q in T)
        for A in [S,{p for p in S if (X[p]+1)**2<2**a}]:
            inside=prod(part(h[p],q) for p in A for q in S)
            candidates={q:[p for p in A if h[p]%q==0] for q in T}
            children=[q for q in T if candidates[q]]
            for par in product(*(candidates[q] for q in children)):
                f=dict(zip(children,par))
                u={p:h[p]//prod(q for q in children if f[q]==p) for p in A}
                assert prod(u.values())*prod(children)==prod(h[p] for p in A)
                assert prod(u.values())<=inside*prod(X[q]//q for q in T)
                assert prod(X[q]//q for q in T)<=2**len(T)*H
                partitions+=1
                for cut in {0,*[X[p] for p in A]}:
                    absorbed={p for p in A if X[p]<=cut}
                    add={q for q in children if f[q] in absorbed}
                    R=F(1,2)*prod(F(X[p]+1,X[p]) for p in absorbed|add)
                    assert (H*prod(u.values()))%odd(R.numerator)==0
                    closures+=1
                    repeated+=any(e[q]>1 for q in add)
print(partitions,'partition and assignment checks,',closures,'closures,',repeated,'including a repeated child')
assert repeated>0

n=0
for q in range(3,202,2):
    # Test even-exponent t=1 as well as v2(q+1).
    for t in {1,((q+1)&-(q+1)).bit_length()-1}:
        B=(q+1)>>t
        for ell in (1,2,3,7,12):
            for cut in (0,1,3,7,16):
                partial=sum(F(comb(ell+v-1,v),(q+1)**(ell+v)) for v in range(cut+1))
                actual=F(1,q**ell)
                loss=1-partial/actual
                assert 0<loss<1
                assert loss**2*2**(t*(cut+1))<=2**(4*ell)
                assert B**(ell+cut)%odd(partial.denominator)==0
                n+=1
print(n,'exact negative-binomial truncations')
