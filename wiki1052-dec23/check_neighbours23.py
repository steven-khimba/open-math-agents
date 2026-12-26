"""Small exact controls for the quotient and discarded factors in (4)-(7)."""
from fractions import Fraction
from math import gcd,lcm
from itertools import combinations
from collections import Counter

def valuation_vector(n):
    z=Counter()
    p=2
    while p*p<=n:
        while n%p==0:
            z[p]+=1
            n//=p
        p+=1
    if n>1:
        z[n]+=1
    return z

def vector(A,d):
    z=valuation_vector(A)
    z.subtract(valuation_vector(d))
    return z

def compare(a,first,second):
    u,A,d,g=first
    v,C,e,h=second
    assert u<v and (2**u*d-A)%g==0 and (2**v*e-C)%h==0
    F=gcd(g,h)
    k=gcd(A*e,C*d)
    loss=gcd(F,k)
    G=F//loss
    B,D=C*d//k,A*e//k
    M=abs((D<<(v-u))-B)
    assert Fraction(C,e)/Fraction(A,d)==Fraction(B,D)
    z=vector(C,e)
    z.subtract(vector(A,d))
    assert Counter({p:abs(t) for p,t in z.items() if t})==valuation_vector(B*D)
    assert M and M%G==0 and A*C%loss==0
    odd=a//(a&-a)
    assert odd//F==lcm(odd//g,odd//h)
    assert a==G*(a&-a)*(odd//F)*loss
    return (loss>1, B==D, G>1, B>D, g!=h)

totals=Counter()
for odd in range(9,220,2):
    entries=[]
    for g in range(3,odd+1,2):
        if odd%g: continue
        for u in range(1,13):
            for d in range(1,18,2):
                A=pow(2,u,g)*d%g
                if A==0: A=g
                if A%2==0: A+=g
                if A<=39:
                    entries.append((u,A,d,g))
    for f,s in combinations(sorted(entries),2):
        if f[0]==s[0]: continue
        flags=compare(odd<<(odd%7),f,s)
        totals['pairs']+=1
        for label,flag in zip(['nonunit loss','same ratio','nontrivial divisor','increasing','different moduli'],flags):
            totals[label]+=flag
for label,n in totals.items():
    assert n>0
    print(label,n)
