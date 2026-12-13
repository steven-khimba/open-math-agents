"""Finite algebra checks for the square-source scale argument."""
from itertools import product
from math import prod
from sympy import Poly, symbols

z = symbols('z')
checks = 0
for n in range(1,6):
    for parents in product(*(range(i) for i in range(1,n+1))):
        for rates in product(range(2),repeat=n):
            if not any(rates):
                continue
            def forest(i):
                scale = 2 if not i else 4*z**rates[i-1]
                return scale*prod(forest(j) for j,b in enumerate(parents,1) if b == i)-1
            P = Poly(forest(0),z)
            r = sum(rates)
            assert P.degree() == r and P.LC() > 0
            assert P.count_roots(0,1) >= 1
            # At the highest positive root the sign changes.
            assert any(mult%2 and f.count_roots(0,1)
                       for f,mult in P.sqf_list()[1])
            for i in range(1,n+1):
                # Omitted nodes form whole subtrees at threshold i.
                def size(j):
                    return rates[j-1]+sum(size(k) for k,b in enumerate(parents,1) if b==j)
                omitted = [j for j,b in enumerate(parents,1)
                           if size(j)<i and (not b or size(b)>=i)]
                assert sum(size(j) for j in omitted) <= sum(v for v in rates if v<i)
            checks += 1
print(checks, 'tree and rate patterns')
