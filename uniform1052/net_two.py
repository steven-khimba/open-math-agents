"""Small bases in the odd-exponent obstruction and the virtual 9 exception."""
from fractions import Fraction as F
if not __debug__: raise RuntimeError('Assertions required')
for q in (3,5,7,11,13):
    tests=0
    for u in range(q+1,2*q,2):
        for s in range(1,u.bit_length()):
            tests+=1
            assert u>F(q*q-q+1,q)*F(2*q,2*q-1)**s
    print(q,tests,'excluded')
assert F(3**4-3**2+1,3**3)*F(6,5)**2<4
print('virtual 9 excluded')
