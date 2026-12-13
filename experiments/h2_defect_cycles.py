"""Finite audits of the backward map and the periodic prime obstruction."""
from math import gcd
from sympy import factorint


def v2(n):
    return (n & -n).bit_length()-1


def cycles(R,M):
    done = set()
    for start in range(1,M+1,2):
        path = {}
        x = start
        while x <= M and x not in done and x not in path:
            path[x] = len(path)
            x = (R+x)>>v2(R+x)
        if x in path:
            yield list(path)[path[x]:]
        done.update(path)


def audit(R,M,C):
    T = sum(v2(R+d) for d in C)
    assert T <= M+(R+M).bit_length()-1
    d = C[0]
    assert (2**T-1)*d % R == 0
    if gcd(d,R)>1:
        return 0
    assert (2**T-1)%R == 0
    for s in range(1,T+1):
        if (2**s+d)%R:
            continue
        r = s
        while 2**r <= R:
            r += T
        y = (2**r+d)//R
        assert y>1 and y%2
        q = min(factorint(y))
        modulus = R*q
        phi = modulus
        for p in factorint(modulus):
            phi = phi//p*(p-1)
        for j in (0,1,7):
            shift = ((r-s)//T-j)%phi
            assert (pow(2,s+(j+shift)*T,modulus)+d)%modulus == 0
        return 1
    return 0


if __name__ == '__main__':
    total = valid = 0
    for M in (1,3,7,15,31,63,127):
        for R in range(1,501,2):
            for C in cycles(R,M):
                total += 1
                valid += audit(R,M,C)
    print(total,'cycles,',valid,'with a compatible power of two')
