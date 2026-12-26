"""Descend from the bottom of a long unit run using prefix sums."""
from math import gcd, prod
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")
H=1000000
sieve=list(range(H+1))
for p in range(2,1+int(H**0.5)):
    if sieve[p]==p:
        for i in range(p*p,H+1,p):sieve[i]=p
primitive=[]
other={}
for p in range(7,H+1,2):
    if sieve[p]!=p:continue
    m=p-1
    while m>1:
        q=sieve[m]
        if pow(2,(p-1)//q,p)==1:break
        while m%q==0:m//=q
    else:
        primitive.append(p)
        continue
    if p<300:
        # Forbidden run inputs are 1-2^(-j), 0<=j<=H.
        ok=(1<<p)-1
        for j in range(p-1):ok &= ~(1<<((1-pow(2,j,p))%p))
        assert not ok & (1<<(p-1))  # first downward move also nonzero
        other[p]=ok
blocks=[prod(p for p in primitive if a<=p<b) for a,b in
        zip((0,256,4096,65536),(256,4096,65536,H+1))]
used=Counter()
def reject(y,factors):
    for group in factors:
        d=gcd(y,group)
        if d>1:
            for p in primitive:
                if d%p==0:
                    used[p]+=1
                    return True
            raise AssertionError
    return False
# At bottom z, after inverse steps the value is (z+y-1)/2^k.
# The numerator after one more letter does not depend on that letter.
front=[(2,g,tuple(other.values())) for g in (5,9)]
counts=[2]
for depth in range(2,111):
    nxt=[]
    for x,k,v in front:
        y=x+(1<<k)
        if reject(y,blocks[:2]):continue
        u=[]
        for p,s in zip(other,v):
            ok=s & ~(1<<((1-y)%p))
            if not ok:
                used[p]+=1
                break
            u.append(ok)
        else:
            if reject(y,blocks[2:]):continue
            for g in (1,5,9):nxt.append((y,k+g,tuple(u)))
    front=nxt
    counts.append(len(front))
    if not front:break
print("primitive",len(primitive),"others",len(other))
print("prefix counts",*counts)
print("prefix total",sum(counts),"first empty",depth,"peak",max(counts))
print("distinct witnesses",len(used),"max",max(used),"rejected parents",sum(used.values()))
assert not front and depth==110 and sum(counts)==32168 and max(counts)==723
assert sum(used.values())*3==2*sum(counts)+2
with open("nine_descent_primes.txt","w") as out:
    print(*sorted(used),file=out)
