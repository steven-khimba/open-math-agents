"""Finite dimension, monomial and local multiplicity controls for DigitStripBound."""
from fractions import Fraction as Q
from math import comb
from sympy import symbols, Poly, expand

if not __debug__:
    raise RuntimeError("Enable assertions")

counts=[0]*4
for d in range(1,10):
    for h in range(1,d+1):
        for p in range(h,d+1):
            z=Q(p,d)
            tau=Q(h,d)
            for D in (2,5,11,21):
                # Translate the strip by a uniform offset between adjacent lattice sites.
                # Here dz is integral, so only the endpoints are exceptional.
                dim=sum(d*D-p*j for j in range(d*D//p+1))
                assert Q(dim,d)==sum(D-j*z for j in range(int(D/z)+1))
                counts[0]+=1
            if tau>z*(1-z):
                D=1000
                k=int(D*z/(z*z+tau))+1
                l=int(D/(z*z+tau))+1
                assert z*k+tau*l>D
                n=d*D//p
                dim=(n+1)*d*D-p*n*(n+1)//2
                assert dim>d*comb(k+1,2)+h*comb(l+1,2)
                counts[1]+=1

T,Z=symbols('T Z')
for m in range(1,8):
    for u in range(m+1):
        for i in range(u+1):
            # Monic degree m, constant order u at T=-1.
            P=Z**m+(T+1)**u + Z**i*(T+1)**(u-i)
            if i==0: P=Z**m+(T+1)**u
            coeff=[Poly(P,Z).nth(j) for j in range(m+1)]
            def order(f):
                return min(sum(e) for e in Poly(expand(f.subs(T,T-1)),T,Z).monoms())
            assert order(P)==u
            rev=sum((coeff[j]*(T+1)**(j-u)).cancel()*Z**(m-j) for j in range(m+1))
            assert order(rev)==m-u
            counts[2]+=1
for k in range(1,40):
    for u in range(k+1):
        assert sum(k-i for i in range(u))==comb(k+1,2)-comb(k-u+1,2)
        counts[3]+=1
print("strip averages, strict costs, inversion, jets",counts)
