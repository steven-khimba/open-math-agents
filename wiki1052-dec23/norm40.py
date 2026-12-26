"""Small exact checks of Power40's norm and shared-root identities."""
from math import gcd,prod
from sympy import symbols, resultant, expand, Poly
Z,W,T=symbols('Z W T')
cases=partial=vanish=0
for a in range(4,17):
    for m in range(1,5):
        t,s=divmod(a,m)
        for H in [(2,),(3,),(4,),(3,5),(2,5),(3,4,5)]:
            for C in (2,4,6,10):
                for D in [tuple(1 for _ in H),tuple(3 if i==0 else 1 for i in range(len(H)))]:
                    X=C*prod(d*2**h-1 for d,h in zip(D,H))-1
                    g=gcd(X,2**a+1)
                    if g==1: continue
                    L=[(m*h+a//2)//a for h in H]
                    if not any(L): continue
                    R=[m*h-a*l for l,h in zip(L,H)]
                    V=sum(max(0,-r) for r in R)
                    f=expand(Z**V*(C*prod(d*Z**r*W**l-1 for d,r,l in zip(D,R,L))-1))
                    norm=int(resultant(Z**m-2,resultant(W**m+1,f,W),Z))
                    assert norm%g**m==0
                    c=[h-t*l for h,l in zip(H,L)]
                    u=sum(max(0,-i) for i in c)
                    F=Poly(expand(2**u*(C*prod(d*T**l*Z**i-1 for d,i,l in zip(D,c,L))-1)).subs(Z,2),T)
                    assert F.eval(2**t)==2**u*X
                    if not norm:
                        vanish+=1
                        assert resultant(F.as_expr(),2**s*T**m+1,T)==0
                    cases+=1
                    partial+=g<X
print('cases',cases,'proper gcd',partial,'zero norms',vanish)
