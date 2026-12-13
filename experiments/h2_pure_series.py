"""Exact checks for the 2-adic expansion used in the row count."""
from fractions import Fraction as F
from math import prod
from sympy import primerange


def val(x):
    return (x & -x).bit_length()-1


def coefficients(m):
    # (log(1+z)/log(1-z)) + 1
    a = [F(0)]
    for j in range(1, m+1):
        lead = F(2,j+1) if j%2 else F(0)
        a.append(lead-sum(a[j-i]/(i+1) for i in range(1,j+1)))
        assert val(a[j].numerator)-val(a[j].denominator) == 1-j
        assert prod(p**(j//(p-1)) for p in primerange(2,j+2))%a[j].denominator == 0
        assert abs(a[j]) <= 2**j
    return a


def residue(a,z,prec):
    result = 0
    for j,c in enumerate(a):
        v = c*z**j
        assert v.denominator%2
        result += v.numerator*pow(v.denominator,-1,2**prec)
    return (result-1) % 2**prec


a = coefficients(100)
count = 0
for t in range(2, 22):
    for sign in (-1,1):
        z = sign*2**t
        for m in range(1, 21):
            prec = (m+1)*(t-1)+1
            r = residue(a[:m+1],z,prec)
            assert pow(1-z,r,2**(prec+t)) == (1+z)%2**(prec+t)
            assert val(r+1) == t
            if t >= 3 and m >= 2:
                assert r >= 2**(2*t-1)-2**t-1
            count += 1
print(len(a)-1,'coefficients and',count,'modular evaluations passed')
