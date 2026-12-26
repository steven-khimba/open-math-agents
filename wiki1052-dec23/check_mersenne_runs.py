"""Use initial coordinates and eliminate candidate exponents by discrete residue tables."""
from math import gcd,isqrt
from collections import Counter
if not __debug__:raise RuntimeError('Enable assertions')
ps=[p for p in range(3,62) if all(p%d for d in range(2,isqrt(p)+1))]
forced=[p for p in ps if len({pow(2,j,p) for j in range(p-1)})==p-1]
logs={p:{pow(2,j,p):j for j in range(p-1)} for p in forced}
def test(x,k):
    rs=[]
    for p in forced:
        a=(x+(1<<k))%p
        if not a:return p
        r=(logs[p][a]-k)%(p-1)
        if gcd(r,p-1)>1 or any((r-b)%gcd(m,p-1) for b,m in rs):return p
        rs.append((r,p-1))
    raise AssertionError("Mersenne residue survived")
v0=[]
for p in ps:
 b=(1<<p)-1
 for j in range(p-1):b &= ~(1<<((1-pow(2,j,p))%p))
 v0.append(b)
front=[(1,0,v0)]
hits=Counter()
for i in range(143):
    nex=[]
    for x,k,v in front:
        y=x+(1<<k)
        u=[]
        for p,b in zip(ps,v):
            s=b&~(1<<((1-y)%p))
            if not s:break
            u.append(s)
        else:
            for g in range(1 if i else 2,9):
                hits[test(y,k+g)]+=1
                nex.append((y,k+g,u))
    front=nex
    print(i+1,len(front))
    if not front:break
print("eliminations",sorted(hits.items()))
assert i+1==143 and not front and sum(hits.values())==82415
