"""Large-abundance five-path profiles needed when a sixth head escapes."""
from functools import lru_cache
from collections import Counter
import sys
from array import array
from bisect import bisect_right
from math import isqrt
def prime_powers(limit):
    sieve=bytearray([1])*(limit+1)
    for p in range(2,isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((limit-p*p)//p+1)
    for p in range(3,limit+1,2):
        if sieve[p]:
            y=p
            while y<=limit:
                yield y
                y*=p

from sympy import factorint
@lru_cache(maxsize=200000)
def factors(n):
    assert 0<n<2**64
    return tuple((int(p),int(e)) for p,e in factorint(n).items() if p!=2)
def run(mode,cap):
    k,depth=5,40

    A=128
    B=2**A
    pool=sorted(prime_powers(cap))
    small=array("H",[0])*(cap+1)
    for r in range(3,isqrt(cap)+1,2):
        if not small[r]:
            for v in range(r*r,cap+1,2*r):small[v]=r
    def fast(n):
        if n>cap:return factors(n)
        f=[]
        while n>1:
            r=small[n] or n
            e=0
            while n%r==0:n//=r;e+=1
            f.append((r,e))
        return f
    counts=Counter()
    misses=[]
    best=(0,())
    stops=Counter()
    def search(rows,seen,tips,forced,num,den):
        nonlocal best
        if num>=2*den: return
        last=rows[-1] if rows else 1
        counts[len(rows)]+=1
        if last>best[0]: best=last,rows
        free=[t for t in tips if t not in forced]
        h=k-len(tips)
        deficit=2*den*B-num*(B+1)
        assert deficit>0,(rows,num,den)
        cut=1+(4*(h+len(free))*den*B)//deficit
        stops["largest cutoff"]=max(stops["largest cutoff"],cut)
        if cut<=last: return
        if len(rows)>=depth or (cut>cap and h):
            misses.append((rows,cut,h,forced))
            return
        if h:
            new=pool[bisect_right(pool,last):bisect_right(pool,cut)]
        else:
            new=[]
            for t in free:
                x=2*tips[t]
                while x<=last+1:x*=2
                while x<=cut+1:
                    new.append(x-1)
                    x*=2
        for y in new:
            assert y<2**64, (y,rows)
            f=fast(y)
            if len(f)!=1: continue
            p,e=f[0]
            if mode==0:
                if y==3:continue
            else:
                if p==3 and e!=1:continue
                if y%3==2:
                    if any(x%3==2 for x in rows):continue
                    if mode==1 and y<13:continue
                    if mode in (2,3) and y!=11:continue
                    if mode in (4,5) and y!=5:continue
                if mode==2 and y==7:continue
                if mode==3 and y==13:continue
                if mode==4 and y in (7,13):continue
                if mode==5 and y in (7,19):continue
            if p in seen or forced.get(p,0)>e:continue
            move=None
            v=y+1
            r=v//(v&-v)
            if r>1:
                if not h and all(tips[t]!=r for t in free): continue
                g=fast(r)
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
                    search(rows+(y,),seen|{p:e},tips|{p:y},newforce,num*(y+1),den*y)
                continue
            n=tips.copy()
            del n[move]
            n[p]=y
            search(rows+(y,),seen|{p:e},n,newforce,num*(y+1),den*y)
    search((),{},{},{},1,1)
    print("prefixes",sum(counts.values()))
    print(k,counts,stops,'largest',best,'misses',len(misses),sorted(misses,key=lambda m:-m[1])[:3])
    assert not misses
if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    for i,c in enumerate([100000,5000000,5000,5000,5000,5000]):
        print("mode",i)
        run(i,c)
