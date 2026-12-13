"""Exact checks for high-row cuts, including crossings in known examples."""
from fractions import Fraction
from math import prod, gcd
from sympy import factorint


def verify(n):
    f = factorint(n)
    rows = {p: p**e for p, e in f.items()}
    a = f[2]
    assert prod(x + 1 for x in rows.values()) == 2*n
    costs = {p: ((x+1) & -(x+1)).bit_length()-1 for p, x in rows.items() if p != 2}
    assert sum(costs.values()) == a+1
    crossings = 0
    for j in range(1, a+1):
        Y = 2**j
        high = {p for p,x in rows.items() if x >= Y}
        low = set(rows)-high
        incoming = prod(p**factorint(rows[r]+1).get(p,0)
                        for r in low for p in high if p!=2)
        outgoing = prod(p**factorint(rows[r]+1).get(p,0)
                        for r in high for p in low)
        cross = {p for p in high if p!=2 and p<Y}
        assert set(factorint(incoming)) <= cross
        assert prod(rows[p] for p in cross)%incoming == 0
        crossings += incoming>1
        L = sum(costs[p] for p in low)
        A = incoming*2**L
        B = 2*outgoing
        xs = [rows[p] for p in high]
        assert A*prod(x+1 for x in xs) == B*prod(xs)
        assert A<B<=2*A
        U = prod(rows[r]+1 for r in low)
        V = 2*prod(rows[r] for r in low)
        reduced = U//gcd(U,V)
        assert reduced == (2**(L-1)*incoming if L else 1)
        assert min(xs)+1 <= (reduced+1)*len(xs)
        suppliers = {q: {p for p,x in rows.items() if (x+1)%q == 0}
                     for q in rows if q != 2}
        split = {q for q in high-{2} if len(suppliers[q]) > 1}
        payments = prod(q**factorint(rows[r]+1).get(q,0)
                        for q in split for r in high-{2})
        W = n//(2**a*(2**a+1)*prod(q for q in suppliers if (2**a+1)%q))
        assert W**2 % payments == 0
        paths = {r: min(q for q in high-{2}-split if suppliers[q] == {r})
                 for r in high-{2} if any(suppliers[q] == {r} for q in high-{2}-split)}
        assert len(paths) == len(set(paths.values()))
        assert all(rows[r]-1 >= 2*(rows[q]-1) for r,q in paths.items())
        ends = high-{2}-paths.keys()
        parts = [(rows[r]+1)>>costs[r] for r in ends]
        count = len(set(parts))
        assert (outgoing*payments) % prod(parts) == 0
        assert prod(2*i+1 for i in range(count)) <= A*payments
        tail = sum(Fraction(Y,x+1) for x in xs)
        assert Fraction(Y,reduced+1) <= tail <= 1+8*count
        assert Y <= (reduced+1)*(1+8*count)
        T = Y//len(xs)
        assert T*(B-A)<=B
        assert prod(factorint(A*B)) <= 2*outgoing*prod(cross)
    return a,crossings


if __name__ == '__main__':
    for n in (6,60,90,87360,146361946186458562560000):
        print(n,verify(n))
