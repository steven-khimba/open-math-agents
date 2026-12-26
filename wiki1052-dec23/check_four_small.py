"""Fixed binary valuation search for covers by up to four pure chains."""
from math import prod, isqrt
from array import array
from collections import Counter
from check_four_relaxed import factors, prime_powers

def odd(n):
    return n // (n & -n)
from bisect import bisect_right

solutions=set()
stats=Counter()
cap=25000000
pool=sorted(prime_powers(cap))
small=array("H",[0])*(cap+1)
for r in range(3,isqrt(cap)+1,2):
    if not small[r]:
        for v in range(r*r,cap+1,2*r):small[v]=r

def fast(n):
    if n>cap:return factors(n)
    out=[]
    while n>1:
        p=small[n] or n
        e=0
        while n%p==0:n//=p;e+=1
        out.append((p,e))
    return out

def search(a, rows, seen, tips, paid, num, den, bits):
    if num>den or bits>a+1:return
    stats["prefixes"]+=1
    if num==den:
        assert bits==a+1 and all(seen.get(q)==e for q,e in paid.items())
        n=prod(rows)<<a
        assert prod(x+1 for x in rows)*(2**a+1)==2*n
        solutions.add(n)
        return
    if bits==a+1:return
    last=rows[-1] if rows else 1
    h=4-len(tips)
    free={t for t in tips if t not in paid}
    if not h:
        if len(paid)!=4:return
        later=[]
        used=set()
        for q,e in paid.items():
            x=q**e
            while x>last:
                if x>=2**64:raise ValueError(x)
                f=factors(x)
                if len(f)!=1 or f[0][0] in seen or f[0][0] in used:return
                used.add(f[0][0])
                later.append(x)
                x=odd(x+1)
            if x not in tips.values():return
        if num*prod(x+1 for x in later)==den*prod(later):
            allrows=rows+tuple(later)
            n=prod(allrows)<<a
            assert prod(x+1 for x in allrows)*(2**a+1)==2*n
            solutions.add(n)
        return
    limit=1+2*den*(h+len(free))//(den-num)
    if limit<=last:return
    stats["largest cutoff"]=max(stats["largest cutoff"],limit)
    assert limit<=25000000,(a,rows,limit)
    needed=prod(q for q,d in paid.items() if (q in seen and seen[q]>d) or (q not in seen and q**d<=last))
    if h==1 and needed>1:
        # Either extend a visible tip or introduce the last head.
        candidates=set()
        for t in free:
            x=2*tips[t]
            while x<=limit+1:
                if x>last+1:candidates.add(x-1)
                x*=2
        for v in range(2*needed*((last+1)//(2*needed)+1),limit+2,2*needed):
            candidates.add(v-1)
    else:
        candidates=pool[bisect_right(pool,last):bisect_right(pool,limit)]
    for y in candidates:
        if len(fast(y))!=1:continue
        (p,e),=fast(y)
        if p in seen or paid.get(p,0)>e:continue
        r=odd(y+1)
        g=fast(r)
        newbits=bits+((y+1)//r).bit_length()-1
        if newbits>a+1:continue
        nt=tips.copy()
        np=paid.copy()
        if len(g)==1 and seen.get(g[0][0])==g[0][1]:
            q=g[0][0]
            if q not in free:continue
            del nt[q]
        else:
            for q,d in g:np[q]=np.get(q,0)+d
            if len(np)>4 or any(q in seen and (q not in tips or b>seen[q]) for q,b in np.items()):continue
        nt[p]=y
        search(a,rows+(y,),seen|{p:e},nt,np,num*(y+1),den*y,newbits)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    for a in range(1,64):
        print(a,stats["prefixes"],flush=True)
        paid=dict(factors((1<<a)+1))
        if len(paid)<=4:
            search(a,(),{},{},paid,(1<<a)+1,2<<a,0)
    print(sorted(solutions),stats)
