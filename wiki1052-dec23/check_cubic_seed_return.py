"""Finite exact checks for CubicSeedReturn.md."""
from fractions import Fraction as Q
from sympy import factorint, symbols, expand

P, K, Z, D, L = symbols("P K Z D L")
pL = K*(D+Z)+Z
N = Z**2-L*Z+L**2
num = K**2*(Z+D)**2 + K*(2*Z-L)*(Z+D) + K*L**2 + N
assert expand(pL**2-L*pL+L**2*(1+K)-num)==0
assert expand(num-(K+1)**2*Z**2-(K+1)*(2*K*D-L)*Z-(K*D)**2+L*K*D-(K+1)*L**2)==0
for e in (3,5):
    polynomial = sum((-1)**j*P**j for j in range(e))
    assert expand((P+1)*polynomial-P**e-1)==0
    count = 0
    for a in range(1,151):
        for p in factorint(2**a+1):
            if p>200000:
                continue
            f = (p**e+1)//(p+1)
            for q in factorint(f):
                t = ((q+1)&-(q+1)).bit_length()-1
                if t>a:
                    continue
                z = a-t
                Z = 2**z
                D = (q+1)>>t
                K = f//q
                l,rem = divmod(K*(D+Z)+Z,p)
                assert not rem and l%2
                n = sum((-1)**j*Z**j*l**(e-1-j) for j in range(e))
                assert n>0 and n%K==0
                if e==3:
                    A = Q(l*l*D*2**t,Z*Z)
                    assert A == K*(1+Q(D,Z))**2+(2-Q(l,Z))*(1+Q(D,Z))+Q(l*l,Z*Z)+Q(n,K*Z*Z)
                    assert l*2**t<=6*p*Z
                count+=1
    print(e,count,'quotient checks')
for h in (4,5,11,30):
    U=2**h
    Z=U**200
    for D in (1,U-1):
        for l in (1,U-1):
            n=Z**2-l*Z+l*l
            for K in (1,U**10,U**10+1,Z//U**10-1,Z//U**10,Z,Z*U**10,Z*U**10+1,2*Z*Z):
                A=K*(1+Q(D,Z))**2+(2-Q(l,Z))*(1+Q(D,Z))+Q(l*l,Z*Z)+Q(n,K*Z*Z)
                if K<=U**10:
                    assert abs(A-K-2-Q(1,K))<=Q(10*U**12,Z)
                elif K<Z//U**10:
                    assert abs(A-K-2)<=Q(10*K*U,Z)+Q(2,K)<1
                elif K<=Z*U**10:
                    assert abs(K+2-A*(1-Q(2*D,Z)))<=Q(30*U**13,Z)
                else:
                    assert abs(Q(n,K)-Z**2/A)<=Q(10*U*Z,K)
print('two symbolic identities and 144 boundary comparisons passed')
