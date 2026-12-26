"""Finite models for simultaneous divisibility and the rotation step."""
from itertools import combinations
from math import prod,isqrt

def distance(t,p):
    return min(t%p,(-t)%p)

def check(d,B,L,t,P):
    assert d>0 and all((d+(B<<L))%((1<<p)-1)==0 for p in [t,*P])
    r=L%t
    C=(d+(B<<r))//((1<<t)-1)
    wB,wC=B.bit_length()+2,C.bit_length()+2
    for p in P:
        if distance(t,p)<=wC+wB or 2**distance(t,p)<=B**2:
            continue
        j=next(j for j in range(p) if all((e+j)%p<p-w for e,w in
                [(t,wC),(0,wC),(L,wB),(r,wB)]))
        a,b,c,e=[(x+j)%p for x in (t,0,L,r)]
        assert (C<<a)+(B<<c)==(C<<b)+(B<<e)
        assert abs(a-b)==abs(c-e)
        shift=C.bit_length()-B.bit_length()
        assert C<<max(0,-shift)==B<<max(0,shift)
        assert all((t+shift-r)%q==0 for q in P)
        assert prod(P)<=2*t
        return True
    if prod(P)>2*t:
        R=max(distance(t,p) for p in P)
        assert 2**(R+t)<=d*B**3*1024
    return False

primes=[i for i in range(3,180,2) if all(i%d for d in range(2,isqrt(i)+1))]
count=rot=0
for t in primes[:16]:
    for P in combinations([q for q in primes if q<t],3):
        if prod(P)<=2*t:
            continue
        Q=prod((1<<p)-1 for p in (t,*P))
        for B in (1,3,7,24,71):
            for L in (0,t-1,sum(P)+t,7*t+3):
                d=(-B*2**L)%Q or Q
                assert not check(d,B,L,t,P)
                count+=1
# Deliberately omit the product condition so a separated rotation is reachable.
for t,p in combinations(primes,2):
    t,p=p,t
    for B in (1,2,3,5):
        for shift in range(4):
            r=t+shift-p
            if r>=t: continue
            L=r+t*((shift-r)*pow(t,-1,p)%p)
            d=(B<<shift)*(2**t-1)-(B<<r)
            rot+=check(d,B,L,t,[p])
assert rot>0
print(count,'product-condition cases and',rot,'separated rotations without the product condition')
