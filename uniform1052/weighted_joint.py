"""Enumerate weighted prefixes through the next unknown base."""
from weighted_tags import *
from math import isqrt
from sympy import integer_nthroot
from functools import lru_cache
@lru_cache(maxsize=100000)
def prime(x):return lib['could_be_prime'](x)
def starts(n):
    base=n*(n+1)//2
    for lo,hi,A,R in prefixes():
        num=A.numerator**n
        den=(2*A.denominator)**n
        for P in tags(n,A,R,hi):
            w=prod(r**(i+1) for i,r in enumerate(P))
            m=max(base,(lo**3//w).bit_length()-1)
            t=w<<m
            while t<lo**3:m+=1;t*=2
            while t*num<hi**3*den:
                assert m<=124
                u=int(integer_nthroot(t,3)[0])
                assert u**3<=t<(u+1)**3
                # t/p^3 <= (1+1/(2p-1))^m. Use the deficit directly.
                # u-p <= u (1-p^3/t) <= u*m/(2p), also p > u/2^(n/3).
                v=min(hi,u)
                if v>=lo and (1<<(n*(n-1)//2))*w*num < v*prod(P)*den:
                    for p in range(v,lo-1,-1):
                        if t*num>=p**3*den or (t-p**3)*2*p>t*m:break
                        if p%2 and p**3<t and prime(p):
                            yield p,P,R,t,m,A
                m+=1;t*=2
if __name__=='__main__':
    import sys
    n=int(sys.argv[1])
    stats=Counter()
    for p,P,R,t,m,A in starts(n):
        stats['starts']+=1
        H=m*t//(t-p**3)+1
        if H>max(524288,p*p):stats['chain']+=1
        if H>isqrt(max(524288,p*p)*p):stats['fork']+=1
    print(n,stats)
