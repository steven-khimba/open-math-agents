"""Exact twentieth powers avoid rounding the fractional weights."""
from fractions import Fraction as F
from itertools import product
from math import prod
from sympy import factorint


def check(n):
    f = factorint(n)
    a = f.pop(2)
    s = 2**a+1
    S = set(factorint(s))
    T = sorted(set(f)-S)
    X = {p:p**e for p,e in f.items()}
    t = {p:((x+1)&-(x+1)).bit_length()-1 for p,x in X.items()}
    d = {p:(x+1)>>t[p] for p,x in X.items()}
    M = {p for p in T if p+1 == 2**t[p]}
    N = set(T)-M
    W = n//(2**a*s*prod(T))
    C = sum(t[p] for p in S)
    count = 0
    for parents in product(*([r for r in f if d[r]%p==0] for p in T)):
        assigned = {r:[] for r in f}
        for p,r in zip(T,parents):
            assigned[r].append(p)
        w = {r:d[r]//prod(assigned[r]) for r in f}
        ws = prod(w[p] for p in S)
        wt = prod(w[p] for p in T)
        assert ws*wt==W
        J=0
        exceptions=0
        for r in S:
            A = set(assigned[r])
            if not A and w[r]<5 or r==3 or 3 in A:
                exceptions+=1
                continue
            j=int(len(A)==1 and A<=M and w[r]==1 and t[r]==1)
            if j:
                q=next(iter(A))
                assert r==2*q-1 and a%4==2
            J+=j
            assert 2**(20*t[r]) <= 4**(20*len(A&N))*2**(10*(len(A&M)+j))*w[r]**19
        assert exceptions<=5
        assert 2**(20*C) <= 4**(20*(len(N)+5))*2**(10*(len(M)+J))*ws**19
        assert prod(F(p,2**t[p]) for p in T)**20*wt**19*162**20 >= F(9,2)**(20*len(N))
        assert F(n*2**17,2**(2*a)*s)**20 * 2**(10*(len(M)+J)) >= W*F(9,8)**(20*len(N))
        count+=1
    assert count
    print(n,len(M),len(N),W,count)


if __name__=='__main__':
    for n in (6,60,90,87360,146361946186458562560000):
        check(n)
