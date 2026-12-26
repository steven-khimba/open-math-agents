"""Check the first interruption of the second consecutive run."""
import check_long_stem as stem
from check_long_stem import P,H,cache,prod

stem.spf = stem.sieve(2000)
stem.base = [p for p in range(3,2000,2) if stem.spf[p]==p and pow(2,P,p)==1]

def allowed(y):
    return all(y%p not in (0,p-1) for p in stem.base)

@cache
def tails(last,y):
    out=[()]
    for e in range(last+1,H+1,2):
        z=(y << (e-last))-1
        if allowed(z):
            out.extend((e,)+rest for rest in tails(e,z))
    return out

def weight(path):
    return sum(1 << (H-e) for e in path)

def profiles(h,w=1):
    total=2 << H
    # A may be absent. B last occurred at -1 and skips 0.
    asleep=[()]
    for e in range(h%2,H+1,2):
        y=-(1 << (h+2+e))-1
        if allowed(y):
            asleep.extend((e,)+rest for rest in tails(e,y))
    rows=[(weight(a)+weight(b),(a,b)) for a in asleep
          for b in tails(-1,1) if not b or b[0]>0]
    for e in range(h%2,H+1,2):
        y=(1 << (h+1+e))-1
        if stem.gcd(h+1+e,w)>1 or not allowed(y):
            continue
        choices=[(e,)+rest for rest in tails(e,y)]+[()]
        updated=[]
        for path in choices:
            b=weight(path)
            for a,paths in rows:
                used=a+b
                new=paths+((path,) if path else ())
                if used<total<=used+len(new)+2+2*(1 << (H-e))//3:
                    updated.append((used,new))
        rows=updated
    return [paths for used,paths in rows if used<total<=used+len(paths)+2]

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    L=58350
    found={h:len(v) for h in range(P) if (v:=profiles(h))}
    print("Residues and counts",found,flush=True)
    assert set(found)=={0,430,1150,1258}
    stem.spf=stem.sieve(stem.N)
    powers=stem.forced(stem.N)
    missing=next(p for p in range(3,stem.N,2) if stem.spf[p]==p and p not in powers)
    print("First missing odd prime",missing,flush=True)
    assert missing>L+H+3
    for lo,hi in [(430,1258),(1258,5000),(5000,L)]:
        w=prod(stem.forced(lo).values())
        assert w%P==0
        stem.base=[p for p in range(3,5000,2) if stem.spf[p]==p and pow(2,w,p)==1]
        tails.cache_clear()
        candidates=[h for h in range(lo,hi) if h%P in found]
        for h in candidates:
            assert not profiles(h,w),h
        print("Excluded in",lo,hi-1,len(candidates),flush=True)
    v=prod(stem.forced(L).values())
    print("Final period bit length",v.bit_length())
    assert v>2**9494+2
    print("All checks passed")
