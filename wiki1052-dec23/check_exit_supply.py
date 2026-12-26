"""Finite local controls, with synthetic prime powers and the five examples."""
from collections import Counter
from math import comb
from sympy import factorint, primerange, n_order
if not __debug__: raise RuntimeError("Enable assertions")
counts=Counter()
for n in [6,60,90,87360,146361946186458562560000]:
    fs=factorint(n)
    rows={int(q):int(q**e+1) for q,e in fs.items()}
    prod=1
    for z in rows.values(): prod*=z
    assert prod==2*n
    used=set()
    for q,e in fs.items():
        if q==2 or e<2: continue
        k=e&-e
        y=int(q**k+1)
        assert rows[q]%y==0
        while True:
            children=[r for r in factorint(y) if r>2 and fs[r]==1]
            if not children: break
            x=min(children)
            assert x not in used
            used.add(x)
            y=x+1
            counts["simple links"]+=1
        assert y-1 not in used or fs.get(y-1)==1
        assert -y not in used
        used.add(-y)
        assert all(r==2 or fs[r]>1 for r in factorint(y))
        counts["terminal labels"]+=1
def v2(n): return (n&-n).bit_length()-1
for q in primerange(3,250):
    j=q.bit_length()-1
    for k in (2,4,8,16):
        z=q**k+1
        factors=factorint(z//2)
        assert all(n_order(q,r)==2*k for r in factors)
        assert min(v2(r-1) for r in factors)<=v2((z-2)//2)<=v2(k)+2*(j+1)
        counts["detecting cases"]+=1
        b=len(factors)
        if 4*b>k: continue
        r=max(factors,key=lambda r:r**factors[r])
        M=1
        while M**(2*b)<2**(j*k): M*=r
        D=1<<(4*b-1).bit_length()
        x=q**(k//D)
        assert z%M==0 and x<M and pow(x,D,M)==M-1
        counts["compressed roots"]+=1
assert min(counts.values())>0 and counts["compressed roots"]
print(dict(counts))
