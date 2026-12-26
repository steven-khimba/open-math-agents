from math import prod
from sympy import primerange,factorint
if not __debug__: raise RuntimeError
def v(n): return (n&-n).bit_length()-1
def odd(n): return n>>v(n)
def A(p,r):
    return ((p**r+1)//(p+1))//(r if (p+1)%r==0 else 1)
def avoid(r,U,T):
    return all((2**(t-1)*u-1)%r for t in range(1,T+1)
               for u in range(1,U+1,2) if (t,u)!=(1,1))
rows=0
for r in primerange(3,50):
    for p in primerange(3,90):
        a=A(p,r)
        if a.bit_length()>104: continue
        Q=factorint(a)
        assert Q and all((q-1)%(2*r)==0 for q in Q)
        T=sum(v(q+1)*f for q,f in Q.items())
        U=prod(odd(q+1)**f for q,f in Q.items())
        m=sum(Q.values())
        B=(p+1)*(r if (p+1)%r==0 else 1)*U*2**T
        k=min(v(q+1) for q in Q)
        assert 0<(B-p**r)*2**k<=(m+1)*B
        assert not avoid(r,min(odd(q+1) for q in Q if v(q+1)==k),k) if U<500 else True
        rows+=1
print(rows,'primitive products and approximation checks')
pairs=0
for r in primerange(3,140):
    h=v(r-1)
    for p in range(3,100,2):
        for x in range(p+4,120,4):
            if ((p+1)%r==0)!=((x+1)%r==0): continue
            assert v(A(x,r)-A(p,r))==v(x-p)+h-1
            pairs+=1
print(pairs,'same-class divided differences')
for q in primerange(3,500):
    for f in range(1,35):
        assert odd(q**f+1)>=odd(q+1)**f
for n in (6,60,90,87360,146361946186458562560000):
    E=factorint(n)
    X={p:p**e for p,e in E.items()}
    S=set(factorint(2**E[2]+1))
    T=set(E)-S-{2}
    R={z for z in T if all((X[s]+1)%z for s in S)}
    Z,rem=divmod(prod(odd(X[p]+1) for p in T),prod(X[q] for q in R))
    W=prod(odd(X[q]+1) for q in R)
    assert rem==0 and prod(odd(q+1)**f for p in T for q,f in factorint(odd(X[p]+1)).items())<=Z*W
print('convexity tests and all five ledgers passed')
for D in (1000,10000,100000):
    rs=list(primerange(D,2*D))
    bad=[r for r in rs if not avoid(r,15,32)]
    print(D,len(bad),'excluded by finite sieve out of',len(rs))
