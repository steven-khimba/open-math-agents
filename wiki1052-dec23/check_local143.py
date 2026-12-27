"""Finite tests for additive isolation and the prime-index moment argument."""
from fractions import Fraction as F
from math import factorial, prod, log2, ceil
from sympy import primerange

def band(ts,M):
    for i in range(4*M+1):
        a=32*M*(i+1)
        if all(not a<d<=a+32*M for d in ts):
            return a
    raise AssertionError('no band')

for M in range(2,151):
    assert band([32*M*(i+2) for i in range(4*M)],M)==32*M*(4*M+1)
    K=ceil(100*M*log2(M))
    assert 32*M*(4*M+2)<=256*M*M
    assert 10**4*M*M*K*K > 2*256*M*M*K*K
print("Boundary-loaded annuli and interval widths",149)
for M in (16,32,64,128,256,512):
    K=ceil(100*M*log2(M))
    assert len(list(primerange(2,K+1)))>8*M
    print('M, K, prime count',M,K,len(list(primerange(2,K+1))))
# Exact disjointness and count of single-successor (h=1) positions.
K=61
M=8
S=10**4*M*M*K*K
centres=[(F(S),256*M*M)]
for k in primerange(2,K+1):
    for r in range(1,k):
        centres.append((F(k*S,r),F(256*M*M*k,r)))
ordered=sorted((x-w,x+w) for x,w in centres)
assert all(y<z for (_,y),(z,_) in zip(ordered,ordered[1:]))
print('Disjoint rational intervals',len(ordered))
# Recenter exponents at k*S before calculating, to avoid powers of size S.
M=16
B=32*M
groups=[[(0,3),(2,5),(B,7)],[(1,9),(3,11)]]
U=[prod(h for t,h in rows) for rows in groups]
assert max(U)<=2**M
for k in primerange(2,60):
    Q=factorial(k)*prod(U)**k
    assert Q<2**(3*k*M)
    val=sum(F(sign*Q,k*(h*2**t)**k) for sign,rows in zip((1,-1),groups) for t,h in rows)
    left=val/F(2**(16*k*M))
    assert abs(left)<1 and (val*2**(k*B)).denominator==1
    assert all(t<=B for rows in groups for t,_ in rows)
    assert Q < 2**(32*k*M)
print('Central lattice and preceding integer separation passed')
