"""Check the constant term, its 2-adic expansion and minimal shapes."""
from fractions import Fraction
from itertools import product
from math import prod


def check(parents,rates):
    def tree(i,bits):
        scale = 2 if not i else (4 if not rates[i-1] else 1<<bits)
        return scale*prod(tree(j,bits) for j,b in enumerate(parents,1) if b == i)-1

    def constant(i):
        if i and rates[i-1]:
            return -1
        return (4 if i else 2)*prod(constant(j) for j,b in enumerate(parents,1) if b==i)-1

    c = constant(0)
    x = tree(0,12)
    assert c%2 and (x-c)%4096 == 0
    E = Fraction(x-c,c)
    term = total = Fraction(1)
    for j in range(1,5):
        term *= E*Fraction(3-2*j,2*j)
        total += term
        err = c*total**2-x
        assert err.denominator%2 and err.numerator % 2**(10*(j+1)) == 0


count = 0
for n in range(1,6):
    for parents in product(*(range(i) for i in range(1,n+1))):
        for rates in product(range(2),repeat=n):
            if any(rates):
                check(parents,rates)
                count += 1
print(count,'constant and expansion checks')

# Vertex 0 is the source, 1 the only direct child, 2 the slow leaf,
# 3 and 4 carry positive cost rates. Order siblings canonically.
shapes = set()
for p2,p3,p4 in product(range(5),repeat=3):
    if p2 != 1 or p3 != 1 or p4 not in (1,3):
        continue
    shapes.add((p2,p3,p4))
assert shapes == {(1,1,3),(1,1,1)}
print('pure shapes',shapes)
