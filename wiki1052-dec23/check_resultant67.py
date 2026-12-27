"""Test triangular eliminations with a prescribed odd modulus."""
from sympy import symbols, resultant, Poly
from random import Random
rng=Random(105267)
for trial in range(60):
    k=1+trial%3
    u=symbols('u0:'+str(k))
    values=[2*rng.randint(1,10)+1 for _ in u]
    D,R,M=1,1,2
    forms=[]
    for i,x in enumerate(u):
        a,b=rng.choice([(1,1),(2,1),(1,2)]) if k<3 or i>0 else (1,1)
        forms.append((D,R,M,a,b))
        D,R,M=D*x,R*x+M,2*M
    W=R
    sub=dict(zip(u,values))
    S=int(W.subs(sub))
    d=1
    for i in reversed(range(k)):
        D,R,M0,a,b=forms[i]
        # At u_i=values[i], F_i vanishes modulo S.
        J=(M0**b)*(values[i]**a)+S
        L=int(((D*M+R)**b).subs(sub)) if i else (M+1)**b
        F=J*(D*M+R)**b-L*M0**b*u[i]**a
        assert int(F.subs(sub))%S==0
        W=resultant(W,F,u[i])
        d*=a+b
        assert int(W.subs(sub))%S==0
        if i:
            assert Poly(W,*u[:i],modulus=2).terms()==[((d,)*i,1)]
        else:
            assert int(W)%2==1
print("60 triangular systems passed divisibility, degree and parity checks")
from fractions import Fraction
from math import gcd
count=0
for Q in range(2,50):
    for P in range(1,Q):
        if gcd(P,Q)>1: continue
        e=1+P%2
        f=1 if (Q-P)%3==0 else 3
        a,b,c,d=e*Q,e*P//2,f*(2*Q+P)//3,f*(Q-P)//3
        for u in [Fraction(P,2*Q),Fraction(P+Q,2*Q)]:
            v1=2*b-a*u
            v2=d*(2+u)-c*(1-u)
            bound=(c+d)*max(v1,0)+max(a*max(-v2,0)+(c+d)*max(-v1,0),a*max(v2,0))
            assert bound==e*f*Q**2*abs(u-Fraction(P,Q))*(1+(v1>0))
            count+=1
print(count,"signed coefficient bounds checked")
