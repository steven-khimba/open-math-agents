"""Exact checks for the sparse product comparison, using synthetic pairs."""
from fractions import Fraction
from itertools import combinations
from math import prod


def val(x):
    def v(n):
        return (n & -n).bit_length()-1
    return v(x.numerator)-v(x.denominator)


indices = (3, 5, 7, 11, 13, 17, 19, 23)
sets = [frozenset(c) for k in range(len(indices)+1)
        for c in combinations(indices, k)]
data = sorted([(sum(I), prod(2**i-1 for i in I), I) for I in sets])
pairs = extensions = 0
for (S,P,I),(T,F,J) in combinations(data, 2):
    if S == T:
        continue
    A = Fraction(F-P, 2**T-2**S)
    B = P-A*2**S
    if min(A,B) <= 0:
        continue
    t = min(I ^ J)
    assert t in J and 2*A/(3*2**t) <= B*(Fraction(1,2**S)-Fraction(1,2**T))
    pairs += 1
    if not I < J or S+val(A/B) < 2:
        continue
    E = J-I
    Q = F//P
    R = A/B*Fraction(2**S,2**t)
    assert len(E)%2 == 0 and val(Q-1) == t == S+val(A/B)
    assert sum(2**(u-t) for u in E) % 2**t == (
        R.numerator*pow(R.denominator,-1,2**t)) % 2**t
    assert 0 < R < 1 and Fraction(1,2**t) <= 1-Fraction(Q,2**(T-S))
    extensions += 1
assert pairs and extensions
print(pairs, extensions)
