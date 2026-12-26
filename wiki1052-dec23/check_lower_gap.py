"""Finite algebra and rational constant checks, not a proof of abc or finiteness."""
from fractions import Fraction as Q
from math import prod
from random import Random
from sympy import factorint

r = Random(1052)
e = Q(1,65536)
b = Q(14,1000)
assert Q(2,10**7)/e < b
assert 2*(1-e) > Q('1.01')*(1+7*e+Q('0.94'))+5*e
assert 1-e > Q('1.01')*(Q('0.95')+3*e)+2*e
assert (2*e+Q(1,2**14))*2**11 < Q('0.20')
assert (1-e)/(2*e) > 2**14
assert Q('0.92')+2*e < Q('0.94')
assert Q('0.95')-3*e > Q('0.94')
assert (2-e)/(1-e) < Q('2.005')
upper = Q('4.01')*e+Q('2.01')*(Q(1,12)+3*b)+Q('1.01')*b
lower = Q('0.92')*(1-3*b)/3
assert upper < Q('0.267') < Q('0.293') < lower
print(f'Limiting upper {float(upper):.8f}, lower {float(lower):.8f}')
def check(x,y,d,f,g):
    assert f*y == d*x*x+(d-f)*x+g-f
    assert f*(y+1) == d*(x+1)**2-(d+f)*(x+1)+f+g
    for u in (0,f-g,2*f):
        assert (2*d*x+d-f)**2 == 2*d*(2*f*y+u)+(d+f)**2-4*d*g-2*d*u

cases = pairs = 0
for n in (6,60,90,87360,146361946186458562560000):
    fac = factorint(n)
    a = fac.pop(2)
    rows = sorted((p**k,p) for p,k in fac.items())
    m = len(rows)
    B,N = 2,1
    D = []
    for x,p in rows:
        D.append(B-N)
        assert 1 <= B-N and (B-N)*min(x,2**a) <= (m+1)*B
        B *= x
        N *= x+1
    D.append(B-N)
    assert D[-1]*(2**a+1) == B
    for i,(x,p) in enumerate(rows):
        if i+1<m:
            check(x,rows[i+1][0],*D[i:i+3])
            cases += 1
        for j,(y,q) in enumerate(rows):
            if (x+1)%q == 0:
                assert D[max(i,j)+1]%q == 0
                pairs += 1
print(f'Five examples, {cases} transitions and {pairs} odd divisibilities')
for _ in range(10000):
    d,N = r.randrange(1,2**64), r.randrange(1,2**64)
    x = r.randrange(N//d+2,2**70)
    f = d*x-N
    y = r.randrange(max(x,N*(x+1)//f)+1,2**140)
    check(x,y,d,f,f*y-N*(x+1))
print('10000 synthetic transitions and 30000 completed square identities passed')

# All-prime ordering, with all possible ratios in this finite range.
from math import gcd
for n in range(2, 10002):
    rows = sorted((p**k,p) for p,k in factorint(n).items())
    sigma = prod(x+1 for x,p in rows)
    c = gcd(sigma,n)
    A,B = sigma//c,n//c
    P,N = A,B
    D = []
    for x,p in rows:
        D.append(P-N)
        assert 1 <= P-N and (P-N)*x <= len(rows)*P
        P *= x
        N *= x+1
    assert P==N
    D.append(0)
    for i,(x,p) in enumerate(rows):
        if i+1<len(rows):
            check(x,rows[i+1][0],*D[i:i+3])
        for q in factorint(x+1):
            if A%q:
                j = next(j for j,(y,l) in enumerate(rows) if l==q)
                assert D[max(i,j)+1]%q == 0
print('10000 all-prime prefix tests for n = 2 through 10001 passed')
