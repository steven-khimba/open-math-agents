"""Finite algebra checks for TwinStrip. No asymptotic claims are tested."""
from math import gcd
from sympy import Poly, symbols, factorint
if not __debug__:
    raise RuntimeError("Enable assertions")

T,Z=symbols('T Z')
counts=[0]*4
for d in range(1,38):
    for s in range(d):
        D=d//(d&-d)
        if gcd(s,D)>1 or (d%4==0 and s%4==2):
            continue
        assert Poly(2**s*T**d+1,T).is_irreducible
        counts[0]+=1
for a in range(2,1000,4):
    p=2**(a//2)+1
    u=2**((a+2)//4)
    assert (p+u)*(p-u)==2**a+1 and gcd(p+u,p-u)==1
    counts[1]+=1
for a in range(2,62):
    f=factorint(2**a+1)
    if len(f)!=2: continue
    for p,e in f.items():
        for V in [1,p,p*p]:
            x=V*p**e
            y=(2**a+1)//(p**e)
            for q in factorint(y+1):
                if q%8==7:
                    assert (x+V*(2**a+1))%q==0 and gcd(x,q)==1
                    counts[2]+=1
for m in range(2,10):
    for j in range(1,m):
        for V in (1,3,7):
            B=1+2*T**4
            P=Z**m+Z**j+3*B**j
            Q=(P.subs(Z,V*B/Z)*Z**m/(3*B**j)).cancel()
            assert Poly(Q,Z).LC()==1
            assert (Q.subs(Z,0)*3-V**m*B**(m-j)).expand()==0
            counts[3]+=1
print("irreducibility, splits, complementary payments, inversion",counts)
