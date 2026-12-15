"""Exact one-step restrictions for the exceptional prefix with unused charge four."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod
from h2_3e19_phase2_reverse_prefix import T,W

EP=(47,127,191,283,1531,3391)
A=F(1803473947459584,1675036836090697)


def survives(p):
    # A missing Fermat congruence proves compositeness for p > 7.
    return all(pow(a,p-1,p)==1 for a in (2,3,5,7))


@cache
def path(p,depth):
    if not depth:
        return F(2,p+1)
    k=next((k for k in range(2,32,2) if survives(k*p-1)),32)
    return (1+F(2,k))/(p+1) if k==32 else (
        1+p*max(path(k*p-1,depth-1),F(2,(k+2)*p)))/(p+1)


def starts(d):
    x=2*d
    while x<=8192:
        x*=2
    for _ in range(10):
        if survives(x-1):
            return path(x-1,3)
        x*=2
    return F(2,x)


def main():
    assert A==F((1<<38)*3**8,prod(EP))
    weights={}
    small=set()
    for mask,c in product(range(64),range(5)):
        d=prod(p for j,p in enumerate(EP) if mask>>j&1)*3**c
        x=2*d
        while x<=8192:
            if x>4096 and survives(x-1):
                small.add(x-1)
            x*=2
        if d>1:
            weights[mask,c]=starts(d)

    @cache
    def best(mask,c):
        if not mask and not c:
            return F(0)
        return max(w+best(mask^s,c-j) for (s,j),w in weights.items()
                   if j<=c and s&mask==s)
    loss=best(63,4)+F(8,3*(1<<17))
    assert not survives((1<<15)-1)
    assert loss<F(295,10**6)<1-A/T
    assert sorted(small)==[4583,6143,6781,6791,6857,6911,8191]
    print('Seven potential next primes:',sorted(small))
    print('Later starts have combined reciprocal loss below 295/1000000.')


if __name__=='__main__':
    main()
