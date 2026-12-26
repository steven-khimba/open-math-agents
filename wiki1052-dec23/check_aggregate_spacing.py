"""Finite tests with exact rationals and actual divisors of 2^a+1."""
from math import prod,isqrt
from fractions import Fraction as Q
from sympy import factorint
def v(n):
    return (n&-n).bit_length()-1
def clog(n):
    return (n-1).bit_length()
def near(x):
    return int(x+Q(1,2))
rows=small=multi=dyadic=0
for d in range(1,57):
    for p,e in factorint(2**d+1).items():
        P=int(p)**int(e)
        for w in (1,3):
            X=P*w
            U=1<<v(X+1)
            qs=list(map(int,factorint((X+1)//U)))
            if not qs:continue
            U*=(X+1)//(U*prod(qs))
            ts=[v(q+1) for q in qs]
            Bs=[(q+1)>>t for q,t in zip(qs,ts)]
            assert X==U*prod(B*(1<<t)-1 for B,t in zip(Bs,ts))-1
            A=len(ts)+1+clog(U*w*prod(Bs))
            for x in (Q(max(ts)), Q(sum(ts),len(ts)),Q(5,2)):
                cs=[near(t/x) for t in ts]
                C=max(1,sum(cs))
                J=A+clog(C)+sum(abs(t-c*x) for t,c in zip(ts,cs))
                for a in (d,d*100003):
                    rows+=1
                    dyadic+=int(a&(a-1)==0)
                    multi+=int(len(ts)>1)
                    assert pow(2,a,P)==P-1
                    assert max(0,sum(ts)-A)**2<=256*a*C*J
                    if a<=256*C*J:continue
                    small+=1
                    L=isqrt(int(C*a/J))
                    # Exact nearest multiple for each small denominator
                    den=next(z for z in range(1,L+1)
                             if abs(z*x-a*near(z*x/a))*L<=a)
                    n=near(den*x/a)
                    W=sum(abs(den*t-a*n*c) for t,c in zip(ts,cs))
                    assert W**2<=9*a*C*J
                    assert W+den*(A+2+clog(den))<a
                    assert clog(P)<=A*den+W+clog(den)
print(dict(rows=rows,small_parameter=small,multiple_children=multi,power_of_two=dyadic))
