"""Finite exact tests of the mixed difference and terminal counts."""
from collections import Counter
from itertools import product,combinations
from fractions import Fraction as F
from math import prod
from sympy import divisors, factorint
if not __debug__: raise RuntimeError("Enable assertions")
stats=Counter()

def subsets(s):
    return [frozenset(c) for i in range(len(s)+1) for c in combinations(s,i)]

def rectangle(blocks, fixed, p, g):
    tree=Counter()
    for bits in product((0,1),repeat=len(blocks)):
        support=fixed.union(*(pair[i] for i,pair in zip(bits,blocks)))
        outer=(-1)**(sum(bits)+len(support))
        for t in subsets(support):
            tree[prod(t)]+=outer*(-1)**(len(support)-len(t))
    first=prod(min(a^b) for a,b in blocks)
    assert min(t for t,x in tree.items() if x)==first
    for t,x in tree.items():
        s=set(factorint(t))
        expected=(-1)**len(s)
        for a,b in blocks:
            proj=s & (a|b)
            expected*=int(proj<=a)-int(proj<=b)
        assert x==expected and abs(x)<=1
        stats['coefficient tests']+=1
    # Compare exact products where exponents are small.
    if g*max(tree)<=5000:
        value=prod((1+F(1,p**(g*t)))**x for t,x in tree.items() if x)
        delta=(value-1)*p**(g*first)*tree[first]
        assert F(1,4)<delta<4
        stats['exact product tests']+=1
    stats['rectangles']+=1

for k in range(1,4):
    blocks=[list(combinations(subsets(s),2)) for s in [(3,5),(7,11),(13,17)][:k]]
    for pairs in product(*blocks):
        for fixed in [frozenset(),frozenset([19])]:
            for p,g in [(2,1),(3,1),(5,2)]:
                rectangle(pairs,fixed,p,g)

# Exhaust all boolean 2-by-3 arrays and 2-by-2-by-2 arrays to test
# the box density lower bound including degenerate pairs.
for shape in [(2,3),(2,2,2),(3,3)]:
    cells=list(product(*(range(n) for n in shape)))
    boxes=[]
    for pairs in product(*(list(product(range(n),repeat=2)) for n in shape)):
        mask=sum(1<<cells.index(c) for c in set(product(*pairs)))
        boxes.append((mask,all(x!=y for x,y in pairs)))
    for f in range(1<<len(cells)):
        density=F(f.bit_count(),len(cells))
        count=sum((b & f)==b for b,_ in boxes)
        assert F(count,len(boxes))>=density**(2**len(shape))
        stats['box density checks']+=1
print(dict(stats))
