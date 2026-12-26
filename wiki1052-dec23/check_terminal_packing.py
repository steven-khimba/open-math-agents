"""Finite controls for the descent and two distinctness arguments."""
from sympy import factorint
from collections import defaultdict
from itertools import product

def check(X, seeds, split, r):
    children = {q: set(factorint(x+1)) - {2} for q,x in X.items()}
    def paths(q):
        choices = children[q] - split
        if not choices:
            yield (q,)
        for s in choices:
            assert s not in seeds and (X[q]+1) % X[s] == 0 and X[s]<X[q]
            for tail in paths(s):
                yield (q,)+tail
    used = set()
    rows = []
    for q in sorted(seeds):
        if r not in children[q]:
            continue
        B = (X[q]+1)//2
        while B%r == 0:
            B //= r
        if B in used:
            continue
        used.add(B)
        assert B%4
        H = B//2 if B%2==0 else B
        rows.append((H,B,list(paths(q))))
    count = 0
    for selection in product(*(row[2] for row in rows)):
        seen, codes = set(),set()
        for (H,B,_), path in zip(rows, selection):
            assert seen.isdisjoint(path)
            seen.update(path)
            direct = len(path)==1
            code = B if direct else X[path[-1]]+1
            assert code<=2*H and not (set(factorint(code))-{2}-split)
            assert (direct,code) not in codes
            codes.add((direct,code))
        count += 1
    return len(rows), count, sum(len(p)>1 for _,_,lst in rows for p in lst)

for n in (6,60,90,87360,146361946186458562560000):
    X = {p:p**e for p,e in factorint(n).items()}
    assert __import__('math').prod(x+1 for x in X.values())==2*n
    sources = defaultdict(set)
    for p,x in X.items():
        for q in factorint(x+1):
            sources[q].add(p)
    split = {q for q in sources if q!=2 and len(sources[q])>1}
    seeds = set(factorint(X[2]+1))
    print(n, 'split',sorted(split),'(rows, selections, indirect paths)',
          {r:check(X,seeds,split,r) for r in sorted(split)})
# Local forest with multiple choices and a chain of length two.
# Each root is prime and pays 3. Exclude overlapping supports by construction.
from sympy import isprime
X = {7:7, 13:13, 23:23, 31:31, 61:61, 43:43}
# 13 -> 7, 23 -> 3, 61 -> 31, 43 -> 11 (split).
roots = set()
for H in (13*23,61*43,1,11,11**2):
    q = next(2*3**i*H-1 for i in range(1,100)
             if isprime(2*3**i*H-1) and 2*3**i*H-1 not in X)
    X[q] = q
    roots.add(q)
result = check(X,roots,{3,11},3)
assert result == (5,4,4)
print('local forest', result)
