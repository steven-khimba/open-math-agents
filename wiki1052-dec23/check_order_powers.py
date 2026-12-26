"""Exact controls for OrderPowers.md. Run with Python and SymPy."""
from collections import Counter, defaultdict
from math import prod
from fractions import Fraction
from sympy import primerange, factorint, n_order
if not __debug__: raise RuntimeError("Enable assertions")
c=Counter()
for q in primerange(2,200):
    for e in range(1,101):
        if q**e>2**78: break
        layers=defaultdict(list)
        for r,v in factorint(q**e+1).items():
            if r==2:continue
            r,v=int(r),int(v)
            d=int(n_order(q,r))//2
            assert e%d==0 and (e//d)%2 and (r-1)%(2*d)==0
            j=e//d
            while j%r==0:j//=r;v-=1
            assert v>0 and (q**d+1)%(r**v)==0 and (q**d+1)%(r**(v+1))
            layers[d].append((r,r**v))
            c['payments']+=1
            c['higher powers']+=int(v>1)
            if j!=e//d:c['lifts']+=1
            if e%2==0:
                assert r%4==1
                for f in range(1,8):
                    assert (r**f+1)%4==2
                    c['third steps']+=1
        stripped=1
        for d,pairs in layers.items():
            mult=prod(m for r,m in pairs)
            assert (q**d+1)%mult==0
            stripped*=mult
            for y in (e,e**2,max(m for _,m in pairs),max(m for _,m in pairs)-1):
                small=[m for r,m in pairs if m<=y]
                assert len(small)*2*d<=y and (q**d+1)%prod(small)==0
                c['cutoffs']+=1
            assert sum((Fraction(1,r) for r,m in pairs),Fraction())<=sum(
                (Fraction(1,2*d*i) for i in range(1,len(pairs)+1)),Fraction())
        odd=q**e+1
        while odd%2==0:odd//=2
        assert odd%stripped==0 and e%(odd//stripped)==0
        c['rows']+=1
assert min(c.values())>0
print(dict(c))
