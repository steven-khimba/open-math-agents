"""Exact numerical checks for the pure Mersenne successor obstruction."""
from fractions import Fraction as F
from sympy import factorint, primerange, isprime


def v2(n):
    return (n & -n).bit_length()-1


def pure(x):
    factors = factorint(x >> v2(x))
    return all(e == 1 and q & (q+1) == 0 for q,e in factors.items())


assert (1-F(4,96))**16 * (1-F(1,4096)) > F(1,2)
assert (1-F(1,8)-F(1,96)-F(1,2048))**4 * (1-F(1,1024)) > F(1,2)
assert pure(3**3+1)
count = 0
for p in range(5, 2001, 4):
    for ell in primerange(3, 110):
        C = (p**ell+1)//(p+1)
        v = v2(ell-1)
        l = v2(p-1)+v-1
        assert v2(C-1) == l
        if l <= 24 and isprime(2**l-1) and C % (2**l-1) == 0:
            q = 2**l-1
            assert (p+1)%q == 0 or (q-1)%(2*ell) == 0
        count += 1
    for e in range(2, 6):
        assert not pure(p**e+1)
print(count, 'valuation checks and', 4*499, 'successor checks')
