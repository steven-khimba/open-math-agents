"""Exact deletion identities with augmented roots, irrespective of perfection."""
from fractions import Fraction
from math import prod
from sympy import divisors, factorint, mobius, n_order, totient

if not __debug__:
    raise RuntimeError("Enable assertions")

def t(x):
    return ((x+1)&-(x+1)).bit_length()-1

def h(x):
    return (x+1)>>t(x)

cases=stages=loss=augmented=0
for a in range(2,61):
    y=2**a+1
    seeds={int(p):int(e) for p,e in factorint(y).items()}
    for c in divisors(a):
        if c%2==0:
            continue
        b=a//c
        for d in divisors(c):
            if d==1:
                continue
            F=prod(Fraction(2**(b*i)+1)**int(mobius(d//i)) for i in divisors(d))
            N=int(b*totient(d))
            base={p:e for p,e in seeds.items() if n_order(2**b,p)==2*d}
            P=F/prod(p**e for p,e in base.items())
            if P.denominator!=1 or not base:
                continue
            P=int(P)
            for extra in range(3):
                roots=[p**(e+extra) for p,e in base.items()]
                J=prod(p**extra for p in base)
                leaves=set()
                for x in roots:
                    if h(x).bit_length()<75:
                        leaves.update(int(q) for q in factorint(h(x)) if q not in seeds)
                U=prod(map(h,roots))//prod(leaves)*prod(map(h,leaves))
                R=set(roots)
                removed=set()
                initial=len(R|leaves)
                cases+=1
                loss+=P>1
                augmented+=J>1
                while True:
                    stages+=1
                    A=prod(Fraction(x+1,x) for x in R|leaves)
                    s=sum(map(t,R|leaves))-N
                    assert A*F/2**N==Fraction(2)**s*P*U/J
                    assert U==prod(removed)*prod(map(h,R))*prod(map(h,leaves))//prod(leaves)
                    if removed or len(R|leaves)<initial:
                        assert P*U!=J
                    if not R|leaves:
                        break
                    x=min(R|leaves)
                    assert U%h(x)==0
                    U=U//h(x)*x
                    if x in R:
                        R.remove(x)
                        removed.add(x)
                    else:
                        leaves.remove(x)
print(cases,'groups,',augmented,'augmented,',loss,'with cyclotomic losses,',stages,'stages')
