"""Finite part of the alternating-repunit deduction. Python 3, no dependencies."""
from fractions import Fraction as F
from math import isqrt

def logbounds(n):
    def series(x):
        t = (x-1)/(x+1)
        lo = 2*sum(t**i/i for i in range(1,41,2))
        return lo, lo + 2*t**41/(41*(1-t*t))
    k = n.bit_length()-1
    return tuple(k*u+v for u,v in zip(series(F(2)),series(F(n,2**k))))

def check(n,a,bonus=False):
    slope = (F('.146745')+F('.04202')-F(1,6))*n-F('.034' if n==13 else '.031')
    assert slope>F('.235')
    low = slope*logbounds(a)[0]-F('.235')*logbounds(a+1)[1]-(F(1,6)-F('.04202'))/a**n
    if bonus: low+=F('.0364')*logbounds(53)[0]
    assert low>F('.189')
    print(n,a,bonus,'lower bound in millionths',int(low*10**6))

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def H(n,a):
    return (a**n+1)//(a+1)

def witness(n,a):
    h = H(n,a)
    p=2
    while p**3<=h:
        if h%p==0:
            assert prime(p)
            if h%(p**3): return p
            while h%p==0: h//=p
        p+=1
    assert h>1
    return 'least prime > cube root'

def noncube(h,a):
    l,r=0,a**4+1
    while r-l>1:
        m=(l+r)//2
        if m**3<=h: l=m
        else: r=m
    assert l**3<h<r**3

if __name__=='__main__':
    check(13,32000)
    check(13,21,True)
    for a in range(21,32000): noncube(H(13,a),a)
    print('strict cube brackets:',32000-21)
    for n,start in [(13,21),(15,22),(17,8),(19,5),(21,4),(23,3),(25,3),(27,3),(29,3),(31,2)]:
        if n>13: check(n,start)
        print(n,[witness(n,a) for a in range(2,start)])
    for m,row in [(17,[7,11,211,23,131]),(19,[13,31,71,11305933,53]),(31,[13,25793611,71,23,55823])]:
        for e,p in zip([3,5,7,11,13],row):
            h=H(e,2**m-1)
            assert prime(p) and h%p==0 and h%(p*p)
    print('15 fork certificates checked')
