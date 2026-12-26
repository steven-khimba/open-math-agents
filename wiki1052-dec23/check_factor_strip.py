"""Finite checks for FactorStrip.md, not a verification of the proof."""
from fractions import Fraction as F
from math import gcd
from itertools import product
from sympy import Poly, symbols
T = symbols('T')
counts = [0]*4
for d in range(1,17):
    for s in range(d):
        factors=Poly(1+2**s*T**d,T).factor_list()[1]
        for A, mult in factors:
            assert mult==1
            g=0
            for (i,) in A.monoms():
                g=gcd(i,g)
            assert d%g==0
            B=Poly(sum(c*T**(i//g) for (i,),c in A.terms()),T)
            assert F(B.degree(),d//g)==F(A.degree(),d)
            assert Poly(1+2**s*T**(d//g),T).rem(B).is_zero
            counts[0]+=1
for den in range(1,19):
    for b in range(1,den+1):
        for j in range(1,b+1):
            z, gamma=F(j,den),F(b,den)
            S=z*(1-z/gamma)+F(1,den**2)
            l=1/(z*z/gamma+S)
            k=l*z/gamma
            assert k*z+l*S==1 and gamma*k*k+S*l*l<1/z
            counts[1]+=1
            if 1>den*z*(1-z/gamma):
                m=den
                n=den*m*z
                assert n*n/b+m*m-m*n>0
                counts[2]+=1
for r in range(1,6):
    for nums in product(range(1,11),repeat=r):
        if sum(nums)>10: continue
        x=F(sum(nums),10)
        share=sum(F(i*(10-i),100) for i in nums)
        assert share<=x-x*x/r<=(1-F(1,r) if r>=2 else F(1,4))
        counts[3]+=1
print("factor reductions, dimension optimisations, genus inequalities, tail checks",counts)
