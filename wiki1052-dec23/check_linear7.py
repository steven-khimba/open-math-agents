"""Exact checks for the affine obstruction and trace estimate, no height assumptions."""
from fractions import Fraction as Q
from math import gcd
from sympy import totient, mobius, Matrix, cyclotomic_poly, symbols, Poly
x=symbols('x')
traces={4:0,6:1}
cases=0
for m,t in traces.items():
    for n,s in traces.items():
        for i in range(1,33):
            for j in range(1,33):
                a=Q(i,j)
                b=(s-a*t)/2
                if a*a+a*b*t+b*b==1:
                    assert (a,b,m)==(1,0,n)
                cases+=1
print("affine trace comparisons",cases)
checks=0
for m in range(2,61):
    f=Poly(cyclotomic_poly(m,x),x)
    assert 2*f.degree()**2>=m
    power=[Poly(x**i,x).rem(f) for i in range(m)]
    trace=[Q(int(mobius(m//gcd(m,i))),int(totient(m//gcd(m,i)))) for i in range(m)]
    for indices in [list(range(m)),[i for i in range(m) if gcd(i,m)==1],
                    [i for i in range(m) if i*i%m<m//2+1]]:
        N=len(indices)
        V=Matrix([[power[i].nth(j) for j in range(f.degree())] for i in indices])
        G=Matrix([[trace[(i-j)%m] for j in indices] for i in indices])
        rank=V.to_DM().rank()
        assert G.to_DM().rank()==rank
        assert N*N<=rank*sum(z*z for z in G)
        checks+=1
print("trace matrices",checks)
