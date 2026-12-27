"""Exact integer checks for the parity certificate, including degree drops."""
from math import gcd
from random import Random
from sympy import Poly, resultant, symbols, primerange
x,y=symbols('x y')
rng=Random(1052)
primes=list(primerange(3,60))
counts={}
for k in range(2,6):
    for trial in range(50):
        p=rng.sample(primes,k)
        e=[rng.randint(1,5) for _ in p]
        h=[rng.randint(1,t) for t in e]
        X=[q**t for q,t in zip(p,e)]
        D=[q**t for q,t in zip(p,h)]
        P=Poly(x,x)
        for i in range(k):
            j=(i+1)%k
            A=rng.choice([1,3,5,7])
            C=2*(A*X[i]//(2*D[j])+1)
            B=C*D[j]-A*X[i]
            assert B%2==1 and A*X[i]+B==C*D[j]
            d=P.degree()
            coeff=P.all_coeffs()
            if j==0:
                Z=sum(t*(-B)**(d-r)*A**r for r,t in enumerate(coeff))
                assert Z%2==1 and Z%D[0]==0
                assert abs(Z)<=sum(map(abs,coeff))*max(A,B)**d
                break
            a=rng.randint(1,4)
            b=rng.randint(1,2)
            g=gcd(X[j]**b,D[j]**a)
            U,V=X[j]**b//g,D[j]**a//g
            F=U*(A*x+B)**a-V*C**a*y**b
            P=Poly(resultant(P.as_expr(),F,x).subs(y,x),x)
            assert P.degree()==b*d and P.eval(X[j])%D[0]==0
            assert P.trunc(2)==Poly(1,x)
            assert sum(map(abs,P.all_coeffs()))<=sum(map(abs,coeff))**a*(max(U,V)*((A+B)**a+C**a))**d
        counts[k]=counts.get(k,0)+1
print('Synthetic cycles checked by length:',counts)
        # end of certificate test
for k in range(2,9):
    for trial in range(100):
        from math import prod
        p=rng.sample(primes,k)
        e=[rng.randint(1,8) for _ in p]
        h=[rng.randint(1,t) for t in e]
        D=[q**t for q,t in zip(p,h)]
        U=[q**(t-s) for q,t,s in zip(p,e,h)]
        L=[rng.choice([1,3,5])*u for u in U]
        C=[2*(l*d//(2*z)+1) for l,d,z in zip(L,D,D[1:]+D[:1])]
        B=[c*z-l*d for c,l,d,z in zip(C,L,D,D[1:]+D[:1])]
        T=prod(C)-prod(L)
        terms=[b*prod(C[:i])*prod(L[i+1:]) for i,b in enumerate(B)]
        assert T>0 and T*D[0]==sum(terms)
        for j in range(1,k):
            R=sum(B[i]*prod(C[:i])*prod(L[i+1:j]) for i in range(j))
            S=sum(terms[j:])
            Z=T*R+prod(L[:j])*S
            assert Z>0 and Z%min(U[j],D[j])==0
print('Balance identities checked on 700 synthetic cycles, 2800 marked positions')

# Exact rational grid, unit H represented by 1200.
cases=0
for t in range(201):
    for v in range(t+1):
        x,s=1800+v,2400+t
        if abs(x-2400)+abs(s-x)<1200:
            continue
        assert 2*v<=t
        assert 4*abs(2*x-3600)+2*abs(3*s-4*x)==6*t
        cases+=1
print('Margin calculation checked at',cases,'rational pairs passing the first inequality')
