"""Exact tests of the core elimination and odd resultant, on synthetic data."""
from random import Random
from sympy import symbols, expand, resultant, Poly
rng=Random(105269)
y=symbols('y')
def odd():
    return rng.randrange(1,24,2)
for trial in range(1000):
    m=2*odd()
    i,B,Ie,W,L,N=[odd() for _ in range(6)]
    R=(i*W+B)
    T0=m*W*L-R*N
    T1=m*L-i*N
    assert T1*R==i*T0+B*L*m
    assert T1*R==i*T0+B*(T1+i*N)
print("1000 scaled core identities passed")
for n in (4,8,16,32):
    for trial in range(50):
        count=rng.randint(3,10)
        marked=rng.randrange(1,count)
        pos=rng.randrange(marked)
        extras=[odd() for _ in range(count)]
        mult=[2*odd() for _ in range(count)]
        extras[marked]=y
        mult[pos]*=2*odd()*y-odd()
        S,M=0,1
        for U,c in zip(extras,mult):
            S=expand(U*S+M)
            M*=c
        F=odd()*y**(n+1)-2*odd()*y+odd()
        assert Poly(S,y,modulus=2).as_expr()==y
        assert resultant(F,S,y)%2==1
print("200 short-path resultant parity tests passed")
from fractions import Fraction
from math import prod
for _ in range(5000):
    modulus=odd()+24
    labels=[rng.randrange(2,100) for _ in range(7)]
    factors=[rng.randrange(2,20) for _ in labels]
    z=rng.randrange(1,1000)
    product=1
    residue=Fraction(1)
    for x,f in zip(labels,factors):
        product*=x
        residue*=Fraction(x*f+modulus*odd(),f)
    T=(product*z)%modulus or modulus
    recovered=T/residue
    # Denominators in a rational congruence must be tracked before reduction.
    den=prod(factors)
    num=int(den*residue)
    assert den%((z*residue-T)/modulus).denominator==0
    assert (z-recovered)/modulus==((z*residue-T)/modulus)/residue
    assert num%((z-recovered)/modulus).denominator==0
print("5000 residue propagation tests passed, including non-coprime factors")
