"""Finite controls for RadicalPayment.md. Python 3 and SymPy."""
from fractions import Fraction
from functools import lru_cache
from math import prod
from sympy import cyclotomic_poly, factorint, n_order, primerange, resultant, symbols, totient

if not __debug__:
    raise RuntimeError("Enable assertions")


def two(x):
    return (x & -x).bit_length() - 1


X = symbols('X')


@lru_cache(None)
def poly(d):
    return cyclotomic_poly(2*d, X - 1).expand()


def check_edge(p, q, d):
    assert q % 4 == 3 and d % 2 == 1 and pow(p, d, q) == q - 1
    v, u = two(p+1), two(q+1)
    A, B = (p+1) >> v, (q+1) >> u
    f = int(totient(d))
    if d == 1:
        assert A % q == 0
    else:
        j, l = next((j, (2*j*v+u)//(2*u)) for j in range(1, 2*f+1)
                    if 2*f*min(j*v % u, (-j*v) % u) <= u)
        r = j*v - l*u
        assert 2*f*abs(r) <= u and j < 2*d
        F = poly(d)
        G = B**l * 2**max(-r, 0) * X**j - A**j * 2**max(r, 0)
        assert F.subs(X, p+1) % q == G.subs(X, p+1) % q == 0
        z = abs(int(resultant(F, G, X)))
        assert z and z % q == 0
        assert z <= (2**(1+j+abs(r)) * A**j * B**l)**f
    # (3), clearing u and exponentiating to base two.
    assert 2**(u*u) <= ((2*A)**u * B**(u+v))**(8*f*f)


orders = {}
for q in primerange(3, 500):
    if q % 4 != 3:
        continue
    for p in primerange(3, 150):
        if p == q:
            continue
        d = int(n_order(int(p), int(q))) // 2
        if d and d <= 21 and pow(p,d,q) == q-1:
            check_edge(p, q, d)
            orders[d] = orders.get(d,0) + 1
print("local cases", sum(orders.values()), sorted(orders.items()))

for n in (6, 60, 90, 87360, 146361946186458562560000):
    e = factorint(n)
    a = e.pop(2)
    S = set(factorint(2**a+1))
    T = set(e) - S
    t = {p:two(p**k+1) for p,k in e.items()}
    b = {p:(p+1) >> t[p] for p in e}
    assert sum(t.values()) == a+1
    assert 2*prod(e) == 2**(a+2-sum(t[p] for p in S))*prod(S)*prod(
        Fraction(b[p]*p,p+1) for p in T)
    print("radical identity", n)

seed_orders, exceptional = {}, 0
for a in range(1,51):
    for p in factorint(2**a+1):
        K = (2**a+1)//p
        for q in primerange(7,300):
            if q%8 != 7:
                continue
            order = int(n_order(int(p), int(q)))
            if order%2 or order>42:
                continue
            d = order//2
            f = int(totient(d))
            u = two(q+1)
            B = (q+1) >> u
            j, l = next((j, (2*j*a+u)//(2*u)) for j in range(1, 2*f+1)
                        if 2*f*min(j*a % u, (-j*a) % u) <= u)
            r = j*a-l*u
            assert 2*f*abs(r)<=u and (d>1 or j==1)
            F = (K**f * cyclotomic_poly(2*d, (X+1)/K)).expand()
            G = B**l * 2**max(-r,0) * X**j - 2**max(r,0)
            assert F.subs(X, 2**a)%q == G.subs(X, 2**a)%q == 0
            z = abs(int(resultant(F, G, X)))
            if not z:
                assert d == 3 and j == 3 and K == 1 and B == 1 and u == 3
                exceptional += 1
            else:
                assert z%q == 0 and z <= (2**(1+j+abs(r))*K**j*B**l)**f
            assert 2**(u*u) <= ((2*K)**u*B**(u+a))**(8*f*f)
            seed_orders[d] = seed_orders.get(d,0)+1
print("seed cases", sum(seed_orders.values()), sorted(seed_orders.items()),
      "exceptional", exceptional)
