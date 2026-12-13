"""Check the mixed-output index bound over all small assignments."""
from itertools import combinations
from math import prod
from sympy import primerange


def subsets(indices):
    for size in range(len(indices)+1):
        yield from combinations(indices, size)


count = exact = 0
for p in primerange(3, 5000):
    t = ((p+1) & -(p+1)).bit_length()-1
    if t > 2:
        continue
    for e in range(3, 20, 2):
        C = (p**e+1)//(p+1)
        indices = [i for i in (2,3,5,7,13,17,19,31) if 2**i-1 <= C]
        for A in subsets([i for i in indices if (p+1)%(2**i-1) == 0]):
            if not A:
                continue
            U = ((p+1)>>t)//prod(2**i-1 for i in A)
            y = (-1)**len(A)*2**t*U-1
            for B in subsets([i for i in indices if i not in A and C%(2**i-1) == 0]):
                V = C//prod(2**i-1 for i in B)
                k = min(A+B)
                diff = (y**e+1)//(y+1)-(-1)**len(B)*V
                assert diff % 2**k == 0
                if not diff:
                    exact += 1
                    assert V != U**(e-1)
                assert 2**k <= (2**(t+4)*U*V)**e
                count += 1
print(count,'mixed assignments,',exact,'exact congruence equalities')

# Exercise the exact-equality branch arithmetically without claiming
# the synthetic values give a factorisation of a successor.
cases = 0
for t in range(1, 6):
    for U in range(1, 16, 2):
        for sign in (-1, 1):
            y = sign*2**t*U-1
            for e in range(3, 16, 2):
                V = (y**e+1)//(y+1)
                assert V > 0
                assert (V == U**(e-1)) == (y == 1)
                cases += 1
print(cases,'synthetic equality comparisons')
