"""Upper bound binary exponent with few odd rows outside simple Mersennes."""
from sympy import primerange, isprime
from functools import lru_cache
from collections import Counter
import sys
from math import isqrt

A = int(sys.argv[2])
stats = Counter()


@lru_cache(1024)
def options(lo,hi):
    out = []
    for p in primerange(lo,hi+1):
        p = int(p)
        out.append((p,p,(p+1)&p != 0))
    for p in primerange(3, isqrt(hi)+2):
        p = int(p)
        x = p*p
        while x <= hi:
            if x >= lo:
                out.append((x,p,True))
            x *= p
    return sorted(out)


def finish(i,low,hi,U,V,h):
    # After including the last small nonfree row x, the residual
    # (V-U-U/x)/V must be positive and at most 2^(1-i)+2^(1-h).
    d = V-U
    if d <= 0:
        return
    x = max(low,U//d+1)
    if x > hi or ((d*x-U) << min(i,h)) > 4*V*x:
        return
    assert i <= h, (i,x,hi,U,V)
    finish(i+1,x,hi,U,V,h)
    if isprime(i) and (i >= 64 or isprime(2**i-1)):
        finish(i+1,x,hi,U<<i,V*(2**i-1),h)


def visit(k,lo,C,U,V,bases):
    stats[k] += 1
    # U/V = half abundance, C product of nonfree rows
    d = V-U
    assert d > 0
    if not k:
        assert 3*C < 2**A
        return
    # One remaining row is at least 2^h by the binary seed.
    h = (A-(3*C).bit_length())//k
    assert h > 0 and d*2**h > 8*V, (k,lo,C,U,V,bases,h)
    # Simple Mersenne tail is bounded by sum 2^-i for 2^i-1 >= lo.
    L = lo.bit_length()
    if k == 1 and d*2**L > 4*V:
        return
    hi = ((k+1)*4*V)//(3*d)
    low = max(lo,U//d+1)
    if low > hi:
        return
    assert hi < 2**h
    if k == 2:
        # Next is either a Mersenne or the only possible nongiant paid row.
        finish(low.bit_length(),low,hi,U,V,max(h,A-(3*C*hi).bit_length()))
    if k <= 2:
        choices = [(2**i-1,2**i-1,False) for i in range(low.bit_length(),hi.bit_length()+1)
                   if low <= 2**i-1 <= hi and isprime(i) and (i >= 64 or isprime(2**i-1))]
    else:
        assert hi < 2**64
        choices = options(low,hi)
    for x,p,paid in choices:
        if p in bases:
            continue
        visit(k-paid,x+1,C*x if paid else C,U*(x+1),V*x,bases|{p})


visit(int(sys.argv[1]),3,1,1,2,set())
print(stats)
