"""Exact multiplicative check of (4) and all deletion rounds."""
from math import prod
from collections import Counter
from sympy import factorint

if not __debug__:
    raise RuntimeError("Assertions required")
counts=Counter()

def test(X, incoming, b, d, h, real):
    odd=set(X)-{2}
    P=X[2]
    def weight(S):
        return prod(X[v] for v in S)
    for v in odd:
        assert X[v]==prod(b[v]**m for m in incoming[v].values())
    R=2*prod(b[v] for v in odd)
    Q=prod(b[v]**(m-1) for v in odd for m in incoming[v].values())
    D=sum(d**j for j in range(h+1))
    first={v for v in odd if any(b[v]**(d*m)>=X[v] for m in incoming[v].values())}
    assert weight(first)<=(R*Q)**d
    occupied=set()
    def single(v,S):
        return {u for u,m in incoming[v].items() if m==1 and u!=2 and u not in S}
    while True:
        B=first|occupied
        layers=[B]
        for _ in range(h):
            nxt=B|{v for v in odd-B if len(single(v,B))<D}
            assert weight(nxt)<=weight(layers[0])*weight(B)*2*P*Q**2*R**(D-1)
            B=nxt
            layers.append(B)
            counts['rounds']+=1
        if B==odd:
            break
        root=min(odd-B)
        tree={root}
        frontier={root}
        for level in reversed(range(h)):
            new=set()
            for v in sorted(frontier):
                children=sorted(single(v,layers[level]|tree))[:d]
                assert len(children)==d
                tree.update(children)
                new.update(children)
            frontier=new
        assert len(tree)==D and tree.isdisjoint(occupied|first)
        occupied.update(tree)
        counts['trees']+=1
    assert P*weight(odd)<=P*(weight(occupied)*(R*Q)**d)**(h+1)*(2*P*Q**2*R**(D-1))**h
    counts['unitary cases' if real else 'synthetic cases']+=1

for n in [6,60,90,87360,146361946186458562560000]:
    X={int(v):int(v**e) for v,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    incoming={v:{} for v in X}
    for u,x in X.items():
        for v,m in factorint(x+1).items():
            incoming[int(v)][u]=int(m)
    for d in range(1,5):
        for h in range(1,4):
            test(X,incoming,{v:v for v in X},d,h,True)

# Balanced regular directed graphs with many overlapping choices.
# These have abstract equal base weights, not prime arithmetic.
for size in [32,64,100]:
    for degree in [8,20,30]:
        V=list(range(3,size+3))
        X={v:2**degree for v in V}
        X[2]=2
        incoming={v:{V[(i+j)%size]:1 for j in range(1,degree+1)} for i,v in enumerate(V)}
        for d in [2,3]:
            for h in [1,2]:
                test(X,incoming,{v:2 for v in X},d,h,False)
print(dict(counts))
