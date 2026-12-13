"""Check the disjoint assignment and size bound on known examples."""
from fractions import Fraction as F
from math import prod
from sympy import factorint


def check(n):
    f = factorint(n)
    a = f.pop(2)
    s = 2**a+1
    S = set(factorint(s))
    T = set(f)-S
    X = {p:p**e for p,e in f.items()}
    t = {p:((x+1)&-(x+1)).bit_length()-1 for p,x in X.items()}
    d = {p:(x+1)>>t[p] for p,x in X.items()}
    assert sum(t.values()) == a+1
    assert max(t[p] for p in S) <= 2
    W = n//(2**a*s*prod(T))
    assert prod(d.values()) == W*prod(T)
    left = d.copy()
    for q in T:
        r = next(p for p in left if left[p]%q==0)
        left[r] //= q
    assert prod(left.values()) == W
    ws = prod(left[p] for p in S)
    wt = prod(left[p] for p in T)
    cost = sum(t[p] for p in S)
    assert 2**cost <= F(16,3)*ws*4**len(T)
    D = {p:(p+1)//2**t[p] for p in T}
    M = sum(v==1 for v in D.values())
    b = sum(v==3 and f[p]%2==1 for p,v in D.items())
    assert wt*3 >= 3**b
    assert prod(F(p,2**t[p]) for p in T)*wt*4**M*30 >= 4**len(T)
    assert F(n,2**a*s) > F(2**a,80*4**M)
    print(n,a,M,W)


if __name__ == '__main__':
    for n in (6,60,90,87360,146361946186458562560000):
        check(n)
