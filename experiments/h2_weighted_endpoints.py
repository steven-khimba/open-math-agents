"""Exact packing and repeated-payment checks across dyadic thresholds."""
from fractions import Fraction
from math import prod
from sympy import factorint


def packing(rows, j, demand):
    Y = 1 << j
    groups = {}
    for x in rows:
        assert x > Y and x % 2
        d = (x+1)//((x+1) & -(x+1))
        groups[d] = groups.get(d, 0) + Fraction(Y, 2*(x-1))
    assert all(0 < w <= 1 for w in groups.values())
    assert demand <= sum(groups.values())
    k = max(0, int(demand))
    # Tail dominance at every price breakpoint proves the log inequality
    # without forming powers with enormous rational denominators.
    for i in range(k):
        assert sum(w for d, w in groups.items() if d >= 2*i+1) >= k-i
    return prod(range(1, 2*k, 2))


def verify(n):
    rows = {p: p**e for p, e in factorint(n).items()}
    assert prod(x+1 for x in rows.values()) == 2*n
    a = rows[2].bit_length()-1
    edges = {(r, q): e for r, x in rows.items()
             for q, e in factorint(x+1).items() if q != 2}
    single = {q for q in rows if sum(v == q for u,v in edges) == 1}
    W = n//(rows[2]*(rows[2]+1)*prod(q for q in rows if q != 2 and (2,q) not in edges))
    paid = dict.fromkeys(edges, 0)
    total = Fraction(1)
    for j in range(1, a+1):
        Y = 1 << j
        high = {r for r,x in rows.items() if x >= Y}
        low = set(rows)-high
        ends = {r for r in high-{2} if not any((r,q) in edges for q in high & single)}
        O = prod(q**e for (r,q),e in edges.items() if r in high and q in low)
        R = Fraction(prod(rows[p]+1 for p in low), 2*prod(rows[p] for p in low)).numerator
        tail = sum(Fraction(Y,rows[p]+1) for p in high-{2})
        lower = Fraction(Y,R+1)-Fraction(Y,rows[2]+1)
        assert lower <= tail <= sum(Fraction(2*Y, rows[p]-1) for p in ends)
        F = packing([rows[p] for p in ends], j, lower/4)
        total *= max(1, Fraction(F*F,O))
        for r,q in edges:
            if r in ends and q in high:
                assert q not in single
                paid[r,q] += Fraction(Y,rows[r]-1)
    for (r,q), v in paid.items():
        if r != 2:
            assert v < 2*min(1, Fraction(min(rows[q], rows[2]), rows[r]-1))
        else:
            assert v == 0
    assert prod(q**edges[r,q] for r,q in paid if paid[r,q])**2 <= W**4
    assert total <= W**4
    return a, total


if __name__ == '__main__':
    for n in (6,60,90,87360,146361946186458562560000):
        print(n,verify(n))
    # Dense odd rows stress repeated odd parts and many nontrivial prices.
    rows = list(range(3, 4096, 2))
    for j in range(1, 12):
        active = [x for x in rows if x > 2**j]
        mass = sum(Fraction(2**j,2*(x-1)) for x in active)
        assert packing(active,j,mass) > 1
    print('dense packing checks',11)
