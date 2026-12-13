"""Extra elliptic curves from the two individual factors of the smaller odd square root."""
from five_rank import *
from gaussian_rows import equations
from itertools import product
from math import prod
from collections import Counter
import subprocess
def splits(A,B,C,t):
    H=sorted(A|B|C)
    done=set()
    for xs in product([0,1],repeat=len(H)):
        f=dict(zip(H,xs))
        if any(equations(A,B,C,t,f)):continue
        U=prod(p for p in C if f[p]);V=prod(C)//U*(2 if t%2 else 1)
        F=prod(p for p in B if f[p]);G=prod(B)//F
        if (U,V,F,G) not in done:
            done.add((U,V,F,G))
            yield U,V,F,G
def ds(A,s):
    U,V,F,G=s
    return tuple(prod(A)*z for z in [U*F,U*G,V*F,-V*G])
def batch(D):
    if not D:return {}
    code='default(parisizemax,256000000);\n'
    code+=''.join(f'd={d};E=ellinit([0,-2*d,0,2*d^2,0]);r=ellrank(E);print(d," ",r[1]," ",r[2]," ",elltors(E)[1])\n' for d in sorted(D))
    proc=subprocess.run(['gp','-fq'],input=code,capture_output=True,text=True,check=True)
    data={}
    for l in proc.stdout.splitlines():
        d,a,b,o=map(int,l.split())
        assert o==2
        data[d]=(a,b)
    if set(data)!=set(D):raise ValueError(proc.stderr[-1000:])
    return data
def records():
    T.rank={}
    for H,A,B,C,t in cases():
        T.primes=list(H)
        D=diag(A,B,C,t)
        curves=T.curves(D)
        T.rank_bounds(curves)
        if all(T.rank[x] for x in curves):
            for split in splits(A,B,C,t):yield (H,prod(A),prod(B),prod(C),t,split,ds(A,split))
if __name__=='__main__':
    rows=list(records())
    cache={}
    print('initial',len(set(r[0] for r in rows)),len(rows),flush=True)
    for i in range(4):
        idx=sorted({r[-1][i] for r in rows}-set(cache),key=abs)
        for j in range(0,len(idx),10):
            data=batch(idx[j:j+10])
            for d,(a,b) in data.items():print('rank',d,a,b,flush=True)
            cache.update(data)
        rows=[r for r in rows if cache[r[-1][i]][1]]
        print('after',i,len(set(r[0] for r in rows)),len(rows),flush=True)
    for r in rows:print('left',r)
