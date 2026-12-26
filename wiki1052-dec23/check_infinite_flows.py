"""Finite weighted-list identities for InfiniteFlows.md."""
from fractions import Fraction
from itertools import permutations
from math import gcd, prod
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")

checked = partial = 0
for n in (6, 60, 90, 87360, 146361946186458562560000):
    rows = [int(p**e) for p,e in factorint(n).items()]
    assert prod(x+1 for x in rows) == 2*n
    odd = [x for x in rows if x%2]
    for length in range(1, min(4,len(odd))+1):
        for chain in permutations(odd,length):
            b, A, V, den, abundance = 0, Fraction(1), Fraction(0), 1, Fraction(1)
            for j,x in enumerate(chain):
                assert 2**b*A*x == abundance*chain[0]
                V += 2**b*A
                t = ((x+1) & -(x+1)).bit_length()-1
                b += t
                abundance *= Fraction(x+1,x)
                if j+1 < length:
                    y = chain[j+1]
                    P = gcd(x+1,y)
                    partial += 1 < P < y
                    A *= Fraction(((x+1)>>t)//P,y//P)
                    den *= y//P
            assert den%V.denominator == 0
            assert chain[0] == 2**b*A*((x+1)>>t)-V
            assert abundance == 1+V/chain[0]
            checked += 1
print('lists',checked, 'partial payments',partial)
