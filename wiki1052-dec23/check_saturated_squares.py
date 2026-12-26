"""Finite algebra tests for the two Subspace Theorem applications."""
from sympy import symbols, expand, Poly, primerange, isprime, factorint
from math import log
x,y,z=symbols('x y z')
forms=0
for m in range(1,10):
    for beta in (1,2,-3):
        F=expand(z*(-beta)**(m+1)+(x*x+1)*((y-beta)**(m+1)-(-beta)**(m+1)).expand()/y)
        assert expand(F*y-(x*x+1)*(y-beta)**(m+1)).subs(z,(x*x+1)/y).cancel()==0
        assert F.coeff(z)==(-beta)**(m+1)
        assert Poly(F,x,y,z).degree(y)<=m
        forms+=1
for n in range(2,101):
    N=12*n*n
    count,rem=divmod(n*N,n-1)
    gain=(n-1)*count*(count-1)//2+count*rem
    assert gain>n*N*(N-1)//2+N*n*(n-1)
edges=0
for q in primerange(3,20000):
    for t in factorint(q*q+1):
        if t==2:continue
        assert t%4==1
        edges+=1
        for ell in (5,13,17,29):
            if t==ell:continue
            k=0
            b=0
            while (q*q+1)%ell**(k+1)==0:k+=1
            while (t*t+1)%ell**(b+1)==0:b+=1
            beta=t%ell**b if b else 1
            assert ((q*q+1)//t*(t-beta)**4)%ell**(k+4*b)==0
print(forms,'translated quotient identities, 99 dimension bounds,',edges,'prime edges')
