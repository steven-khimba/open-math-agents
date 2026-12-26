"""Finite exact checks of multilinearity and directional log curvature."""
from itertools import product
from math import prod
from collections import Counter

def expand(node):
    factor, mark, kids = node
    terms = {0 if mark is None else 1 << mark: factor}
    for kid in kids:
        sub = expand(kid)
        assert all(not (x & y) for x in terms for y in sub)
        terms = {x | y: a*b for x,a in terms.items() for y,b in sub.items()}
    terms[0] = terms.get(0,0)-1
    return terms

def jet(node, h, u):
    factor, mark, kids = node
    slope = 0 if mark is None else u[mark]
    p = factor if mark is None else factor << h[mark]
    first, second = p*slope, p*slope*slope
    for kid in kids:
        a,b,c = jet(kid,h,u)
        p,first,second = p*a, first*a+p*b, second*a+2*first*b+p*c
    p -= 1
    assert p>0 and p*second <= first*first
    return p,first,second

def leaf(i):
    return (2*i+1,i,[])
count=Counter()
for d in range(1,7):
    chain=leaf(0)
    for i in range(1,d):
        chain=(1,i,[chain])
    trees=[chain,(2,None,list(map(leaf,range(d)))),
           (3,0,list(map(leaf,range(1,d)))),
           (4,None,[(2,None,list(map(leaf,range(j,d,2)))) for j in range(min(2,d))])]
    for tree in trees:
        terms=expand(tree)
        assert terms[(1<<d)-1]>0
        h=tuple(range(3,3+d))
        for u in product((-1,0,1), repeat=d):
            if not any(u): continue
            p,b,c=jet(tree,h,u)
            assert p*c<b*b
            vals=[0]*3
            for mask,coef in terms.items():
                indices=[i for i in range(d) if mask>>i & 1]
                mon=coef << sum(h[i] for i in indices)
                rate=sum(u[i] for i in indices)
                for k in range(3): vals[k]+=mon*rate**k
            assert vals==[p,b,c]
            count[d]+=1
print(dict(count),sum(count.values()),'directional checks passed')
