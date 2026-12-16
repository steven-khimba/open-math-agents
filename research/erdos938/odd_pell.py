"""Finite tests for the primitive norm-two orbit decomposition."""
from math import isqrt, gcd
from rays import deficient

def coords(t,k):
    x,y=t,1
    for _ in range(k):
        x,y=(t*t-1)*x+t*(t*t-2)*y,t*x+(t*t-1)*y
    return x,y

def kernels(N):
    # Sieve out square factors from t²−2 via the prime roots.
    D={t:t*t-2 for t in range(3,N+1,2)}
    prime=bytearray([1])*(N+1)
    for p in range(2,N+1):
        if not prime[p]: continue
        for i in range(2*p,N+1,p):prime[i]=0
        if p%8 not in (1,7):continue
        # Find roots modulo p via a Tonelli-Shanks implementation.
        from sympy.ntheory.residue_ntheory import sqrt_mod
        for r in sqrt_mod(2,p*p,all_roots=True):
            for t in range(r if r%2 else r+p*p,N+1,2*p*p):
                while D[t]%(p*p)==0:D[t]//=p*p
    return D

N=100000
D=kernels(N)
least={}
for x,d in D.items():
    t=least.setdefault(d,x)
    assert isqrt((x*x-2)//d)**2*d==x*x-2
    k=0
    while coords(t,k)[0]<x:k+=1
    assert coords(t,k)[0]==x
    if k:print('repeat',d,t,2*k+1,x)
print('odd inputs',len(D),'primitive seeds',len(least))
print('squarefree seeds avoiding indices divisible by 3, 5 or 7',
      sum(d==t*t-2 and gcd(d,105)==1 for d,t in least.items()))
tests=0
for t in range(3,202,2):
    for k in range(50):
        x,y=coords(t,k)
        w=t*t-2
        assert x*x-2==w*y*y and (y-2*k-1)%w==0
        assert all(y%p==0 for p in deficient(w))==all((2*k+1)%p==0 for p in deficient(w))
        if x<1000000:
            assert (not set(deficient(x*x-2)))==all((2*k+1)%p==0 for p in deficient(w))
        tests+=1
print('norm and index tests',tests)
assert coords(5,11)[0]==15191131279719638885
