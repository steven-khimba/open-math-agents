"""Finite exact checks for Cyclotomic10 and the subdivision in Diffuse10."""
from math import gcd,lcm,prod
from sympy import Poly, cyclotomic_poly, symbols, totient, factorint
if not __debug__:
    raise RuntimeError("Enable assertions")
x=symbols('x')
polys=drops=0
for f in ((1+x)/2,(1+x**2)/2,1+x,1+x+x*x,1-x+x*x,2+x,1+2*x+x**3,
          1+x+x**4,1+x**2,1+x**3,1+x**4,1+x**5,1+x**6):
    d=int(Poly(f,x).degree())
    support=gcd(*(a for (a,) in Poly(f,x).monoms()))
    for j in (1,2,3):
        for m in range(2,37,2):
            D=int(totient(m))
            if D<=d or D*j*d>72:
                continue
            h=Poly(cyclotomic_poly(m,x).subs(x,f.subs(x,x**j)),x)
            for g,_ in h.factor_list()[1]:
                rmax=gcd(*(a for (a,) in g.monoms()))
                for r in range(1,rmax+1):
                    if rmax%r or gcd(j*support,r)!=1:
                        continue
                    v=g.degree()//r
                    B=(2 if m%8==0 else 1)*prod(p-1 for p in factorint(m) if r%p)
                    assert (B*(2 if r%4==0 else 1))%r==0
                    assert (v*r)%totient(lcm(m,r))==0
                    assert v%totient(prod(factorint(r)))==0
                    assert v*r*totient(gcd(m,r))>=D*totient(r)
                    polys+=1
                    drops+=r>1
print(polys,'admissible rational divisors,',drops,'nontrivial subdivision losses')
groups=kernels=0
for r in range(2,151):
    for c in range(0,r,prod(factorint(r))):
        groups+=1
        for b in range(1,r):
            a=1+c*b
            h=0
            offsets=set()
            has_translation=False
            while h not in offsets:
                offsets.add(h)
                if h and (c*h)%r==0:
                    has_translation=True
                h=(a*h+b)%r
            if not has_translation:
                kernels+=1
                assert r%4==0 and b%2==1 and len(offsets)==2
print(groups,'affine groups,',kernels,'nonidentity generators avoiding translations')
trials=0
for p in (2,3,5):
    for N in range(1,9):
        for ell in (3,5,7):
            if gcd(ell,N)!=1:
                continue
            for s in range(N):
                for f,_ in Poly(1+p**(ell*s)*x**N,x).factor_list()[1]:
                    g=Poly(f.as_expr().subs(x,x**ell),x)
                    assert any(h.degree()<=f.degree() for h,_ in g.factor_list()[1])
                    trials+=1
print(trials,'proper factors after odd refinement')
