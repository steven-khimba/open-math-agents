"""Finite controls for FermatCofactors. Run with assertions enabled."""
from math import isqrt, prod
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")


def odd(x):
    return x // (x & -x)


def admissible(k):
    u = odd(k + 1)
    return isqrt(u)**2 == u


hits = descents = 0
for a in range(2, 101):
    f = 2**a + 1
    for p in factorint(f):
        p = int(p)
        k = f // p
        if not admissible(k):
            continue
        hits += 1
        assert all(q % 8 != 7 for q in factorint(p + 1))
        if k in (1, 3):
            d = {1: 1, 3: 2}[k]
            assert (p + 1) * f == p * (2**a + 2**d)
            descents += 1
print("admissible factors", hits, "descent identities", descents)

for n in (6, 60, 90, 87360, 146361946186458562560000):
    powers = {int(p): int(p)**int(e) for p,e in factorint(n).items()}
    assert prod(x + 1 for x in powers.values()) == 2*n
    f = powers[2] + 1
    for p in factorint(f):
        p = int(p)
        if not admissible(f//p):
            continue
        x = powers[p]
        qs = [q for q in powers if q != 2 and (x+1)%q == 0]
        big = [q for q in qs if (powers[q]+1)%8 == 0]
        assert odd(x+1) % (prod(big)*odd(p+1)) == 0 if (x+1)%(p+1)==0 else not big
        assert odd(x+1)*4**(1+len(qs)) >= p*prod((powers[q]+1)&-(powers[q]+1) for q in qs)
    print("verified", n)
