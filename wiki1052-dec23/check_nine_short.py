"""Small descent checks for three forbidden patterns, after sixty ones."""
from math import isqrt
if not __debug__: raise RuntimeError("Enable assertions")
primes=[p for p in range(7,62) if all(p%d for d in range(2,isqrt(p)+1))]
initial=[{z for z in range(1,p) if all((1+(z-1)*2**j)%p for j in range(61))}
         for p in primes]
for mode,limit,total in [('no9',143,20603),('no5',7,15),('separated',77,2787)]:
    front=[(initial,False)]
    count=0
    for d in range(1,limit+1):
        nxt=[]
        for residues,last in front:
            for t in (1,5,9):
                if t==1 and d==1:continue
                if mode=='no9' and t==9:continue
                if mode=='no5' and t==5:continue
                if mode=='separated' and last and t!=1:continue
                vals=[]
                for p,opts in zip(primes,residues):
                    s={((r+1)*pow(2,-t,p))%p for r in opts if r!=p-1}
                    if not s:break
                    vals.append(s)
                else:nxt.append((vals,t!=1))
        front=nxt
        count+=len(front)
        if not front:break
    print(mode,d,count)
    assert not front and d==limit and count==total
