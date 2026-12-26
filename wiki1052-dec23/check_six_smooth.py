"""Smooth sixth head. Adapted from the restricted ledger of check_six_pairs.py."""
from sympy import isprime
from itertools import combinations
from check_three_small_power import check_even_powers

def products(primes, cap):
    if not primes:
        yield 1
        return
    q,*rest=primes
    n=1
    while n<=cap:
        for x in products(rest,cap//n):
            yield n*x
        n*=q

from collections import Counter
from check_four_relaxed import factors
def run(primes):
    k,depth=5,50

    A=128
    B=2**A

    counts=Counter()
    misses=[]
    stops=Counter()
    def search(rows,seen,tips,forced,num,den):
        if num>=2*den: return
        last=rows[-1] if rows else 1
        counts[len(rows)]+=1
        free=[t for t in tips if t not in forced]
        h=k-len(tips)
        deficit=2*den*B-num*(B+1)
        assert deficit>0,(rows,num,den)
        cut=1+(4*(h+len(free))*den*B)//deficit
        stops["largest cutoff"]=max(stops["largest cutoff"],cut)
        if h:stops["head"]=max(stops["head"],cut)
        if cut<=last: return
        if len(rows)>=depth:
            misses.append((rows,cut,h,forced))
            return
        new=[]
        odds=[tips[t] for t in free]
        if h:
            odds.extend(products(primes,(cut+1)//2))
        for r in odds:
            x=2*r
            while x<=last+1:x*=2
            while x<=cut+1:
                new.append(x-1)
                x*=2
        for y in new:
            assert y<2**64, (y,rows,forced)
            f=factors(y)
            if len(f)!=1: continue
            p,e=f[0]
            if p in seen or forced.get(p,0)>e:continue
            move=None
            v=y+1
            r=v//(v&-v)
            if r>1:
                if not h and all(tips[t]!=r for t in free): continue
                g=factors(r)
                if len(g)==1 and seen.get(g[0][0])==g[0][1]:
                    move=g[0][0]
                    if move not in free:continue
            newforce=forced
            if move is None:
                if not h:continue
                newforce=forced.copy()
                for q,d in (g if r>1 else ()):
                    newforce[q]=newforce.get(q,0)+d
                    if q in seen and (q not in tips or newforce[q]>seen[q]):break
                else:
                    if set(newforce)<=set(primes):search(rows+(y,),seen|{p:e},tips|{p:y},newforce,num*(y+1),den*y)
                continue
            n=tips.copy()
            del n[move]
            n[p]=y
            search(rows+(y,),seen|{p:e},n,newforce,num*(y+1),den*y)
    search((),{},{},{},1,1)
    assert not misses
    return sum(counts.values()),stops["head"]

def all_mersenne(pairs):
    counts=0
    cutoff=0
    for extra in pairs:
        for r,s in combinations(mersenne,2):
            count,h=run((r,s)+extra)
            counts+=count
            cutoff=max(h,cutoff)
    print("Recipient sets", pairs, "prefixes", counts, "head cutoff", cutoff, flush=True)
    return cutoff

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    check_even_powers()
    mersenne=tuple(2**j-1 for j in range(3,53) if isprime(2**j-1))
    print("Mersenne list",mersenne)
    assert all_mersenne([()])<=112629913
    assert (2**128+1)%59649589127497217==0
    for p in (5,17,257,65537):
        assert isprime(p)
    for p,k,ds in [(17,2,(7,19,157)),(257,5,(7,19)),(65537,4,(7,31,43))]:
        v=(p**(2**k)+1)//2
        w=(v+1)//2
        for d in ds:
            assert isprime(d) and w%d==0
        assert w%p
        if len(ds)<3:
            assert w%(7*7)!=0 and w%(19*19)!=0 and w>7*19
    all_mersenne([(5,), (17,41761)])
    groups={}
    for q in range(129,112000001,128):
        if not isprime(q):continue
        b=32
        while (q-1)%(4*b)==0:
            if pow(2,b,q)==q-1:
                groups.setdefault(b,[]).append(q)
            b*=2
    print("Fermat groups",sorted(groups.items()),flush=True)
    small=[(q,) for qs in groups.values() for q in qs if q<=56314957]
    assert all_mersenne(small)<=222400523
    both=[pair for qs in groups.values() for pair in combinations(qs,2)]
    all_mersenne(both)
