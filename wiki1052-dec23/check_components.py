"""Replay component cuts with exact prime multiplicities on all known examples."""
from collections import Counter
from fractions import Fraction
from math import prod
from pathlib import Path
import ast

# Read the literal data without running the independent height tests.
tree = ast.parse(Path(__file__).with_name('check_height.py').read_text())
known = ast.literal_eval(next(x.value for x in tree.body if isinstance(x, ast.Assign)
                              and x.targets[0].id == 'known'))

for e in known:
    X = {p:p**v for p,v in e.items()}
    edge={}
    for p,x in X.items():
        w=x+1
        edge[p]=Counter()
        for q in e:
            while w%q==0:
                w//=q
                edge[p][q]+=1
        assert w==1
    odd=set(e)-{2}
    reach={p:{p}|(set(edge[p])-{2}) for p in odd}
    for r in sorted(odd):
        for p in odd:
            if r in reach[p]:
                reach[p].update(reach[r])
    scc={frozenset(q for q in reach[p] if p in reach[q]) for p in odd}
    pending=odd.copy()
    inventory=X[2]+1
    count=0
    while pending:
        C=next(C for C in scc if C<=pending and
               all(not (set(edge[p])&C) for p in pending-C))
        I=prod(q**edge[p][q] for p in set(e)-C for q in C)
        O=prod(q**edge[p][q] for p in C for q in odd-C)
        c=sum(edge[p][2] for p in C)
        assert inventory%I==0 and 1<=O<I<=X[2]+1
        A,B=I,2**c*O
        rows=sorted(X[p] for p in C)
        for j,x in enumerate(rows):
            assert Fraction(A,B)==prod(Fraction(y,y+1) for y in rows[j:])
            assert 0<(B-A)*x<=len(rows)*B
            A*=x+1
            B*=x
        assert A==B
        inventory=inventory//I*O
        pending-=C
        count+=1
    assert inventory==1
    print(prod(X.values()),count,'components, exact balances passed')
