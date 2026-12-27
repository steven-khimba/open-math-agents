"""Exact congruence samples, not unitary perfect numbers."""
from random import Random
from fractions import Fraction
rng = Random(105267)
for n in range(1, 13):
    for trial in range(1000):
        m0,m1=[2*rng.randint(1,30) for _ in range(2)]
        S0,S1,I0,I1,T,Tp=[2*rng.randint(0,30)+1 for _ in range(6)]
        m=m0*m1
        base=rng.choice([3,5,7,11,13])
        U,B=[base**rng.randint(1,15) for _ in range(2)]
        ratio=Fraction(B,U**n)
        L,J=ratio.numerator,ratio.denominator
        S=S0*U*I1+m0*S1
        W=Tp*m0*B-Tp*S0-I0*m*T
        residue=Tp*m0*L*(-m0*S1)**n-J*(Tp*S0+I0*m*T)*(S0*I1)**n
        assert residue%2==1
        assert (W*J*(S0*I1)**n-residue)%S==0
        assert (W%S!=0 or abs(residue)>=S)
print("12000 odd residue and congruence tests passed for n=1,...,12")
