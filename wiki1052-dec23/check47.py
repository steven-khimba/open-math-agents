"""Exact local checks of the signed split and the order restriction."""
from math import gcd, prod
from sympy import divisors, cyclotomic_poly, Symbol, totient, primerange, isprime, n_order
X=Symbol('X')
def F(m,s):
    return 2**m+1+s*(1 if m%8 in (1,7) else -1)*2**((m+1)//2)
A={}
if not __debug__: raise RuntimeError("Enable assertions")
for m in range(1,1002,2):
    ds=divisors(m)
    for s in (-1,1):
        den=prod(A[e,s] for e in ds[:-1])
        A[m,s],rem=divmod(F(m,s),den)
        assert not rem and abs(A[m,s].bit_length()-1-int(totient(m)))<=4
    assert gcd(F(m,1),F(m,-1))==1
    assert F(m,1)*F(m,-1)==4**m+1
    if m<=151:
        assert A[m,1]*A[m,-1]==cyclotomic_poly(4*m,X).subs(X,2)
print('501 signed levels, 76 independent cyclotomic comparisons passed')
count=0
for t in primerange(3,62):
    p=2**(t+1)-3
    if not isprime(2**t-1) or not isprime(p): continue
    order=int(n_order(2,p))
    m=order//4
    assert order%8==4 and (2**(t-1)-1)%m==0
    if m==1: continue
    r=int(n_order(2,m))
    assert (t-1)%r==0
    for j in range(1,100,2):
        u=m*j
        D=int(n_order(2,u))
        assert D%r==0 and (totient(u)//totient(m))%(D//r)==0
        count+=1
print(count,'paired order lifts passed')
