"""Check the path divisor and penultimate defect bounds with exact integers."""
from math import gcd, prod
from sympy import factorint


def check(n):
    rows = {p: p**e for p, e in factorint(n).items()}
    assert prod(x + 1 for x in rows.values()) == 2*n
    binary = rows.pop(2)
    s = binary + 1
    count = 0
    for p, x in rows.items():
        cost = (x+1) & -(x+1)
        assert n == 6 or 8*n > binary*cost**3
        if s % p == 0:
            continue
        b = (p+1) & -(p+1)
        if x != p:
            assert 4*((s+x)//cost)**2 >= s
            assert 8*n*((s+x)//cost)**3 > binary**4
            continue
        h, D = binary//b, (p+1)//b
        assert h*b == binary
        others = [y for y in rows.values() if y != p]
        V, U = 2*prod(others), prod(y+1 for y in others)
        d = (V-U)//gcd(V,U)
        assert d == h+D and 8*n*d**3 > binary**4 and 8*n > binary*b**3
        X, C, K = p, 1, 0
        while True:
            (r,) = [r for r,y in rows.items() if (y+1)%X == 0]
            m = (rows[r]+1)//X
            X, C, K = rows[r], m*C, m*K+1
            g = gcd(X,s)
            assert X == C*p-K and 0 < K < C
            assert (C*D+h*(C+K)) % g == 0
            assert n % (binary*s*p*(X//g)) == 0
            assert 2*(D+2*h)*(X//g) > p
            count += 1
            if X != r or s % r == 0:
                break
    return count


for n in (6, 60, 90, 87360, 146361946186458562560000):
    print(n, check(n))
