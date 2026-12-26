"""Finite controls for Escape.md. The proof for all parameters is written."""
from pathlib import Path
from math import prod
from itertools import combinations_with_replacement
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parent
def read(name):
    return [tuple(map(int, row.split())) for row in (root/name).read_text().splitlines()]
rows=read("check_escape.log")
assert rows==read("replay_escape.log")
assert len(rows)==1133 and sum(t for _,_,t in rows)==121434426
assert (256,450,5063) in rows
for b,last,total in [(4,102,13003675),(8,109,101235971),(16,81,2613646),
                      (32,81,693041),(64,145,854642),(128,273,1361560),(256,529,1671891)]:
    data=[(n,t) for bb,n,t in rows if b==bb]
    start=225 if b==256 else b.bit_length()+1
    assert [n for n,_ in data]==list(range(start,max(110,2*b+18)+1))
    assert max(n for n,t in data if t)==last and sum(t for n,t in data)==total
print("1133 checkpoints, 121434426 prefix tuples, 5063 at the deletion test")
def prime(n):
    return n>1 and all(n%d for d in range(2,int(n**0.5)+1))
def down(v):
    u=v+1
    t=(u&-u).bit_length()-1
    return t,u>>t
def F(d,r):
    return (2**(d*r)+1)//(2**d+1)
count=0
for b in (4,8,16,32):
    for p in (11,13,17,19,23,29,31):
        d=b*p
        v=F(d,p)
        for _ in range(d-1):
            t,v=down(v)
            assert t==1
        t,v=down(v)
        assert t==d+1 and v==F(d,p-2)
        assert 1<F(b,p-2)<v and v%F(b,p-2)==0
        count+=1
print(count, "reverse descents to a composite quotient")
for k in range(1,8):
    for ex in combinations_with_replacement(range(1,8),k):
        tau=prod(i+1 for i in ex)
        if tau>8 or sum(ex)<3:continue
        for i in ex:
            if i>=2 and i*tau//(i+1)<=3:assert ex==(3,)
        if k>=3:assert ((ex[0]+1)*(ex[1]+1)-1)*prod(i+1 for i in ex[2:])>=6
print("All multiplicity patterns with tau at most 8 checked")
# Inspect the actual translated prefix sets before and after the deletion,
# allowing both a full initial run and a last marker after a long zero gap.
rng=Random(1052)
qs=[q for q in range(3,62) if prime(q)]
def good(m,w,q):
    used=set()
    z=((1<<m)-1)+(w<<m)
    while z:
        j=(z&-z).bit_length()-1
        used.add(j)
        z&=z-1
    v=((1<<m)-1)+(w<<m)
    return len({(v%2**j)%q for j in used})<q
def remove(w):
    return (w%(1<<150))+((w>>151)<<150)
for j in range(120):
    m=rng.randrange(226,520)
    # First form is a run. Second form has a final gap covering the cut.
    w=((1<<151)-1)+(rng.getrandbits(110)<<151) if j%2 else rng.getrandbits(90)+(1<<rng.randrange(151,290))
    assert all(good(m,w,q)==good(m-1,remove(w),q) for q in qs)
print("2040 comparisons of omission before and after deletion")
pairs=0
for s in range(3,1000,2):
    if not prime(s):continue
    for e in range(3,25,2):
        t,y=down(s**e)
        if t<2:continue
        z=(s+1)>>t
        if z==1:assert s==2**t-1 and prime(t)
        else:
            ell=next(k for k in range(3,z+1,2) if z%k==0)
            assert y%ell==0
            while y%ell==0:y//=ell
            assert y>1
        pairs+=1
print(pairs, "odd-power checks for the Mersenne exception")
