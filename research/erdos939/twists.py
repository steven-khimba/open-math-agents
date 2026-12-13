"""Enumerate fourth-power classes of primitive 4-full triples with specified exceptional primes."""
from itertools import product
from functools import lru_cache
import sys, subprocess
from collections import Counter
@lru_cache(None)
def fourths(p):
    return {pow(i,4,p) for i in range(1,p)}
def viable(abc, *, odd_roots=False):
    a,b,c=abc
    # a is the even term, b and c the odd ones, a > 0. Coefficients carry signs.
    if ((a if odd_roots else 0)+b+c)%16: return False
    for p in set(primes)|{3,5,7,11,13,17,19,23,29,31,37,41}:
        if p==2:continue
        f=fourths(p)
        if a*b*c%p==0:
            s,t=[n for n in abc if n%p]
            if -s*pow(t,-1,p)%p not in f:return False
        else:
            # At least two nonzero terms. If all three are nonzero, normalise the last.
            if any(-s*pow(t,-1,p)%p in f for s,t in [(a,b),(b,c),(a,c)]):continue
            if not any((-c-a*x)*pow(b,-1,p)%p in f for x in f):return False
    return True
def classes():
    for pattern in product(range(10),repeat=len(primes)):
        magnitudes=[1,1,1]
        for p,k in zip(primes,pattern):
            if k:magnitudes[(k-1)//3]*=p**(1+(k-1)%3)
        a,b,c=magnitudes
        for e in range(4):
            for i,j in [(-1,-1),(-1,1),(1,-1)]:
                if i*b>j*c:continue
                yield (a*2**e,i*b,j*c)
def reduce4(d):
    for p in [2]+primes:
        while d%p**4==0:d//=p**4
    return d
def curves(t):
    a,b,c=t
    return [reduce4(a*b*c*i) for i in t]
def rank_bounds(ds):
    uncached=sorted(set(ds)-set(rank))
    if not uncached:return
    code='default(parisizemax,256000000);\n'
    code+=''.join(f'print({d}, " ",ellrank(ellinit([0,0,0,{d},0]))[2])\n' for d in uncached)
    p=subprocess.run(['gp','-fq'],input=code,capture_output=True,text=True,check=True)
    for row in p.stdout.splitlines():
        d,r=map(int,row.split());rank[d]=r
    if not set(uncached)<=set(rank):raise RuntimeError(p.stderr)
if __name__=='__main__':
    primes=list(map(int,sys.argv[1:]))
    rank={}
    candidates=list(classes())
    survivors=[t for t in candidates if viable(t)]
    print('primes',primes,'classes',len(candidates),'local',len(survivors),flush=True)
    for i in range(3):
        rank_bounds(curves(t)[i] for t in survivors)
        survivors=[t for t in survivors if rank[curves(t)[i]]>0]
        print('after quotient',i,len(survivors),flush=True)
    for t in survivors:print(t,curves(t),[rank[d] for d in curves(t)])
    for d,r in sorted(rank.items()):print('D',d,'upper',r)
