"""Six paths, restricted pairs of odd recipients."""
from collections import Counter
from check_four_relaxed import factors
def run(primes):
    k,depth,cap=6,50,10000

    A=200
    B=2**A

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
        if len(rows)>=depth:
            misses.append((rows,cut,h,forced))
            return
        new=[]
        odds=[tips[t] for t in free]
        if h:
            a,b=primes
            z=1
            while 2*z<=cut+1:
                w=z
                while 2*w<=cut+1:
                    odds.append(w)
                    w*=a
                z*=b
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
    print("prefixes",sum(counts.values()))
    print(k,counts,stops,'largest',best,'misses',len(misses),sorted(misses,key=lambda m:-m[1])[:3])
    assert not misses
if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    for pair in [(17,41761),(641,6700417),(274177,67280421310721)]:
        print(pair)
        run(pair)
