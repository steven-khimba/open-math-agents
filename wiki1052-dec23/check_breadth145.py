"""Finite checks for Breadth145, including adversarial chain placements."""
from itertools import product
from math import prod

cases = 0
for width in range(2, 6):
    for exps in product(range(1, 7), repeat=width):
        total = prod(e+1 for e in exps)
        D = max(exps)
        rest = list(exps)
        rest.remove(D)
        other = prod(e+1 for e in rest)
        assert sum(rest) <= other-1
        assert D*2 <= total
        assert sum(exps) <= width*D
        for cutoff in (1, (D+1)//2, D):
            # Each chain fixes all coordinates except its own.
            kept = (D+1-cutoff)*other
            assert kept-sum(exps) >= total//2-cutoff*other-(other-1)
        cases += 1
print("exponent vectors checked", cases)
count = 0
for N in range(1, 151):
    for K in range(1, N+1):
        for first in range(1, K+1):
            assert K-first+1+(N-K) == N-first+1
        weight = sum(i*i for i in range(1,K+1)) + (N-K)*K*K
        assert 6*weight == 2*K*K*(3*N-2*K)+3*K*K+K
        count += 1
print("layer sums and repeated final charges checked", count)
