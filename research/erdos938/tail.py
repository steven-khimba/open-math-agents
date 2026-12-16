"""Reproduce the two polynomial obstructions, using exact integer arithmetic."""
from fractions import Fraction
from math import gcd

def polynomial(n):
    a,b=[1],[-3,2]
    for _ in range((n-3)//2):
        a,b=b,[-2*x+2*y-z for x,y,z in zip(b+[0],[0]+b,a+[0,0])]
    return b

def quotient(n):
    b=polynomial(n)
    c=[Fraction(1)]
    for k in range(len(b)):
        c.append(c[-1]*Fraction(2*k+3,2*k+2))
    part=[sum(b[i]*c[i-j] for i in range(j,len(b))) for j in range(len(b))]
    assert part[0]==0
    return part[1:]

def evaluate(cs,t):
    v=0
    for c in reversed(cs):
        v=v*t*t+c
    return v

def P(n,t):
    if n==1:return t
    # odd-index Chebyshev recurrence
    a,b=t,2*t**3-3*t
    for _ in range((n-3)//2):
        a,b=b,2*(t*t-1)*b-a
    return b

def run():
    blocked=set()
    for m in [7,15]:
        q=quotient(m)
        print(m,q)
        for k in range(105):
            N=23*(2*k+1)
            if N%m:continue
            blocked.add(k)
            t=P(N//m,5)
            x=P(m,t)
            assert x==P(N,5)==t*evaluate(polynomial(m),t)
            D=1 if m==7 else 8
            A=evaluate(q,t)*D
            assert A.denominator==1
            base=(t*t-1)//(1 if m==7 else 4)
            assert base**3*D**2==(t*t-1)**3
            Q=A.numerator**2*base**3
            assert (x-1)**2<Q<x*x-2
    assert len(blocked)==21
    print('Blocked residues modulo 105:',sorted(blocked))
    print('Surviving residue count:',105-len(blocked))
if __name__=='__main__':run()
