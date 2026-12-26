from math import prod
from sympy import primerange, factorint
if not __debug__: raise RuntimeError
def v(n): return (n&-n).bit_length()-1
def odd(n): return n>>v(n)
steps=rows=0
for r in primerange(3,62):
    for p in range(3,151,2):
        c=r if (p+1)%r==0 else 1
        A=(p**r+1)//((p+1)*c)
        if A.bit_length()>112: continue
        Q=sorted([q for q,f in factorint(A).items() for _ in range(f)])
        assert Q and all(q%(2*r)==1 for q in Q)
        B=(p+1)*c*prod(odd(q+1) for q in Q)
        S=sum(v(q+1) for q in Q)
        for j,q in enumerate(Q):
            N=B<<S
            assert p**r<N and (N-p**r)*(q+1)<=(len(Q)-j+1)*N
            B=B//odd(q+1)*q
            S-=v(q+1)
            assert B==(p+1)*c*prod(Q[:j+1])*prod(odd(x+1) for x in Q[j+1:])
            steps+=1
        assert B==p**r+1 and S==0
        rows+=1
print(rows,'primitive products,',steps,'prefix checks')
# Discrete lower sum ≥ integral minus first rectangle.
from fractions import Fraction
for D in range(1,151):
    for h in range(1,81):
        s=sum(max(0,D-2*j*h) for j in range(1,D//(2*h)+1))
        assert s>=Fraction(D*D,4*h)-D
print('12000 triangular sums checked')
# Verify simultaneous dyadic exclusions against direct search at finite scales.
for X in [1024,4096,16384]:
    L=X.bit_length()-1
    primes=list(primerange(X,2*X))
    excluded=set()
    for b in range(1,L//2+2):
        T=2**b
        for t in range(1,T+1):
            for u in range(1,X//T**2+1,2):
                z=(u<<(t-1))-1
                if z>0: excluded.update(r for r in factorint(z) if X<=r<2*X)
    for r in set(primes)-excluded:
        for t in range(1,2**(L//2)+1):
            u=pow(2,1-t,r)
            if u%2==0: u+=r
            if (t,u)==(1,1): u+=2*r
            assert 4*max(t,2)**2*u>X
    print('unscaled dyadic test',X,len(primes)-len(excluded),'survivors of',len(primes))
