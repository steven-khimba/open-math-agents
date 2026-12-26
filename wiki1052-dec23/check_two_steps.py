"""Finite exact checks for TwoSteps.md. Python 3 and SymPy."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, prod
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")
stats=Counter()

def test_paths(n,allowed):
    X={p:int(p**e) for p,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    up={}
    for p,x in X.items():
        if p==2: continue
        t=((x+1)&-(x+1)).bit_length()-1
        for q,y in X.items():
            if q!=2 and t in allowed and (x+1)==(y<<t):
                assert q not in up
                up[q]=p
    b=len(X)-1-len(up)
    up={q:p for q,p in up.items() if {q,p}.isdisjoint({3,5,7})}
    chains=[]
    for q in set(X)-set(up.values()):
        row=[X[q]]
        while q in up:
            q=up[q]
            row.append(X[q])
        chains.append(row)
    assert sorted(sum(chains,[]))==sorted(X.values())
    chains.sort()
    k=len(chains)
    assert k<=b+7
    abundance=F(1)
    tops=1
    for row in chains:
        assert F(1,2*tops)<=1-abundance/2<=F(3*k,row[0])
        loss=1-prod(F(x,x+1) for x in row)
        assert loss<=F(3,row[0])
        abundance/=1-loss
        tops*=row[-1]
        assert tops%abundance.denominator==0
        stats['abundance cuts']+=1
    assert abundance==2
    stats['covers']+=1

for n in (6,60,90,87360,146361946186458562560000):
    for mask in range(1,64):
        test_paths(n,{j+1 for j in range(6) if mask>>j&1})


# Finite state proof that the total excess is at most 17 at every
# length along a path with steps 1..4 and all bases different from 3,5,7.
# A positive cycle would contradict the very same potential test.
def bound_paths(modulus,cap,penalty,limit):
    states=[(x,prev) for x in range(modulus) if gcd(x,modulus)==1
            for prev in ([0,1,5] if penalty else [0])]
    def edges(x,prev):
        for t in range(1,cap+1):
            y=((x<<t)-1)%modulus
            if gcd(y,modulus)!=1: continue
            cost=t-1-(penalty if {prev,t}=={1,5} else 0)
            yield (y,t if penalty and t in (1,5) else 0),cost
    # Longest weight starting at each state. Stopping is always allowed.
    w=dict.fromkeys(states,0)
    links={s:list(edges(*s)) for s in states}
    for _ in range(len(states)+1):
        next_w={s:max([0]+[v+w[t] for t,v in links[s]]) for s in states}
        if w==next_w: break
        w=next_w
    else: raise AssertionError("positive cycle")
    for s in states:
        for t,v in links[s]: assert w[s]>=v+w[t]
    top=max(w[x,prev] for x,prev in states if prev==0)
    assert top<=limit
    print("modulus",modulus,"states",len(states),"step bound",cap,
          "penalty",penalty,"maximum excess after penalty",top)
bound_paths(105,4,0,17)
bound_paths(105*31,6,120,1000)

for t in range(2,16):
    p=min(factorint(2**t-1))
    for y in range(min(p,128)):
        x=y
        hits=[]
        for j in range(1,2*p+1):
            x=((x<<t)-1)%p
            assert x==(y-j)%p
            if not x: hits.append(j)
        assert len(hits)==2
        stats['two hits']+=1
print(dict(stats))
