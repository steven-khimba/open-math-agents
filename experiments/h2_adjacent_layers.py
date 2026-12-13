"""Finite checks for the adjacent prime-step obstruction."""
from math import gcd
from sympy import factorint, primerange


def v2(x):
    return (x & -x).bit_length()-1


def good(x, y):
    if gcd(x+1, y) != 1:
        return False
    while y > 1:
        i = v2(y-1) if y % 4 == 1 else v2(y+1)
        q = 2**i-1
        if q <= 1 or y % q or y % (q*q) == 0:
            return False
        y //= q
    return True


def step(x, l):
    return (x**l+1)//(x+1)


def audit():
    count = 0
    for x in range(3, 300, 2):
        for l in primerange(3, 24):
            for m in primerange(3, l+1):
                c, d = step(x,l), step(x**m,l)
                assert v2(c-1) == v2(d-1) == v2(x-1)+v2(l-1)-1
                if x%4 == l%4 == m%4 == 3:
                    assert v2(c-d) == v2(x+1)+1
                if x%4 == 1 and v2(l-1) != v2(m-1):
                    continue
                assert not good(x, step(x,l*m))
                count += 1
    print(count, 'adjacent pairs')
    for p in primerange(3, 60):
        for e in range(3, 18, 2):
            d = (p**e+1)>>v2(p+1)
            f = factorint(d)
            loss = sum(b-int(q & (q+1) == 0) for q,b in f.items())
            groups = {}
            for l,b in factorint(e).items():
                key = v2(l-1) if p%4 == 1 else 0
                groups[key] = groups.get(key,0)+b
            assert loss >= max(int(p%4 == 1), sum(b//2 for b in groups.values()))
    print('factor counts passed')


if __name__ == '__main__':
    audit()
