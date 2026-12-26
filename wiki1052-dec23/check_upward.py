"""Exact adjacent cuts, including alternative orders as algebraic controls."""
import ast
from pathlib import Path
from math import prod, gcd
from itertools import permutations
from random import Random
from collections import Counter
tree=ast.parse(Path(__file__).with_name('check_height.py').read_text())
known=ast.literal_eval(next(t.value for t in tree.body if isinstance(t,ast.Assign) and t.targets[0].id=='known'))
rng=Random(1052)
for e in known:
    X={p:p**v for p,v in e.items()}
    edge={}
    for p,t in X.items():
        y=t+1
        for q in e:
            d=1
            while y%q==0:
                y//=q
                d*=q
            if d>1: edge[p,q]=d
        assert y==1
    true=sorted(set(e)-{2},key=X.get)
    orders=permutations(true) if len(true)<7 else [true]+[rng.sample(true,len(true)) for _ in range(500)]
    stats=Counter()
    for order in orders:
        S=set(true)
        def cut():
            I=prod(w for (p,q),w in edge.items() if p not in S and q in S)
            L=prod(w for (p,q),w in edge.items() if p in S and q not in S)
            assert I<L<2*I
            return I,L,L-I
        I,L,D=cut()
        for v in order[:-1]:
            J=prod(w for (p,q),w in edge.items() if p not in S and q==v)
            S.remove(v)
            U=prod(w for (p,q),w in edge.items() if p==v and q in S)
            A=(X[v]+1)//U
            II,LL,DD=cut()
            assert II*J==I*U and LL*J*A==L*X[v]
            assert D*A*U==I+D+J*A*DD
            assert (D+J*A*DD)%gcd(I,U)==0
            stats['adjacent identities']+=1
            if list(order)==true:
                stats['sorted']+=1
                assert D*X[v]<=2*len(true)*I
                assert D*J*A*II<=4*len(true)*I**2
                for q in S:
                    if U%q==0:
                        assert e[q]>1
                        stats['upward edges']+=1
            I,L,D=II,LL,DD
    print(prod(X.values()),dict(stats))
