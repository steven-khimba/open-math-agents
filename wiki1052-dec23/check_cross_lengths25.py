"""Finite models for the two-prime argument. No distribution claims."""
from math import gcd,lcm
from collections import defaultdict, Counter

def prime(n):
    return n >= 2 and all(n%d for d in range(2,int(n**.5)+1))

def primitive(q):
    return prime(q) and len({pow(2,i,q) for i in range(q-1)})==q-1

for word in ('551','5511','55111','551111','551131','5511571','5511155571'):
    y=1
    for g in word:
        y=(y<<int(g))-1
    z=(y-1)//((y-1)&-(y-1))
    assert bin(z-1)[2:].startswith('111101')
print('Seven suffixes passed')

primes=[q for q in range(3,1200,2) if primitive(q)]
witness=0
missing=Counter()
tests=indices=hits=0
for q in primes:
    for ell in range(3,int(q**.5)+1,2):
        if not prime(ell) or (q-1)%ell: continue
        m=(q-1)//ell
        if not m%ell: continue
        r=next((p for p in primes if (p-1)%m==0 and (p-1)%ell),None)
        if r is None:
            missing[m]+=1
            continue
        witness+=1
        # Classify every coset pair by its ell-th powers.
        sizes=Counter((pow(z,ell,q),pow(1-z,ell,q)) for z in range(2,q))
        assert max(sizes.values())<=ell
        for R in [3,5,7]:
            if R in (r,q): continue
            w=(q+3*r)%37
            a=pow(2,w,q)*pow(R,-1,q)%q
            if pow(a,m,q)==1: continue
            T=11
            if T in (q,r):continue
            for h0 in (2,7):
                cq=(1-T*pow(2,-h0,q))%q
                cr=(1-T*pow(2,-h0,r))%r
                if not cq:continue
                ar=pow(2,w,r)*pow(R,-1,r)%r
                # Check all i mod ell in several fixed classes mod r-1.
                for j in range(min(9,r-1)):
                    z=(1-cr*pow(ar,j,r))*pow(T,-1,r)%r
                    if not z:continue
                    h=next(t for t in range(r-1) if pow(2,-t,r)==z)
                    c=T*pow(2,-h,q)%q
                    d=cq*pow(a,j,q)%q
                    seen=set()
                    for k in range(ell):
                        i=j+k*(r-1)
                        assert (T*z+cr*pow(ar,i,r))%r==1
                        b=cq*pow(a,i,q)%q
                        seen.add(b)
                        assert pow(b,ell,q)==pow(d,ell,q)
                    assert len(seen)==ell
                    count=sum(pow(1-b,ell,q)==pow(c,ell,q) for b in seen)
                    assert count==sizes[pow(c,ell,q),pow(d,ell,q)]
                    tests+=1
                    indices+=ell
                    hits+=count
assert all(v==1 for v in missing.values())
print('Witnesses',witness,'unwitnessed complementary factors',len(missing))
print('Residue classes',tests,'indices',indices,'admissible indices',hits)
assert tests and 0<hits<indices
