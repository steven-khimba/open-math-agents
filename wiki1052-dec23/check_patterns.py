"""Finite controls for LayerPatterns. Synthetic cuts only impose local balances."""
from ast import Assign, literal_eval, parse
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path
from sympy import factorint
known = literal_eval(next(x.value for x in parse(Path('check_height.py').read_text()).body
                          if isinstance(x, Assign) and x.targets[0].id == 'known'))
c = dict(known_configs=0, synthetic=0, layers=0, cuts=0, markers=0,
         partial_markers=0, cross_checks=0, child_larger_than_parent=0)

def valuation(x,q):
    if isinstance(x,F):
        return valuation(x.numerator,q)-valuation(x.denominator,q)
    e=0
    while x%q==0:
        e+=1
        x//=q
    return e

def check(a,X,real):
    Y=2**a+1
    outputs={p:x+1 for p,x in {2:2**a,**X}.items()}
    fac={p:factorint(t) for p,t in outputs.items()}
    bases=set().union(*fac.values())-{2}
    assert set(X)<=bases
    incoming={q:{p:f.get(q,0) for p,f in fac.items() if q in f} for q in bases}
    if real:
        assert prod(outputs.values())==2**(a+1)*prod(X.values())
    else:
        # Unused factors terminate externally. Include only balanced or
        # underfunded destinations. Fill any deficit with external unit inputs.
        bases.update(X)
    valid=set()
    for q in X:
        deficit=valuation(X[q],q)-sum(incoming[q].values())
        if real:
            assert deficit==0
        if deficit>=0:
            valid.add(q)
            for i in range(deficit):
                incoming[q][-1-i]=1
    optional=sorted(q for q in valid if len(incoming[q])>1)
    for mask in range(1<<len(optional)):
        Q=(bases-valid)|{q for i,q in enumerate(optional) if mask>>i&1}
        targets=sorted(bases-Q)
        choices=[[p for p,v in incoming[q].items() if v==max(incoming[q].values())] for q in targets]
        for values in product(*choices):
            parent=dict(zip(targets,values))
            rest={q:valuation(X[q],q)-max(incoming[q].values()) for q in targets}
            c['known_configs' if real else 'synthetic']+=1
            A=a&-a
            seen=set()
            cuts=[]
            for l in sorted([p for p,k in factorint(a//A).items() for _ in range(k)],reverse=True):
                c['layers']+=1
                g=A
                A*=l
                layer=(2**A+1)//(2**g+1)
                exceptional=gcd(layer,2**g+1)
                G=[q for q in targets if parent[q]==2 and (layer//exceptional)%q==0]
                for v in G:
                    assert v not in seen
                    seen.add(v)
                    G.extend(q for q in targets if parent[q]==v)
                for k in range(len(G)+1):
                    P=set(sorted(G,key=X.get)[:k])
                    U=set(G)-P
                    R=F(layer,2**(A-g))*prod(F(X[v]+1,X[v]) for v in U)
                    c['cuts']+=1
                    if k==0:
                        for q in Q:
                            assert valuation(R,q)==valuation(layer,q)+sum(fac[v].get(q,0) for v in G)
                        for q in targets:
                            assert abs(valuation(R,q)-valuation(exceptional,q))<=rest[q]
                    for v in P:
                        if parent[v] not in P:
                            assert valuation(R,v)>=valuation(X[v],v)-rest[v]
                            c['markers']+=1
                            c['partial_markers']+=int(rest[v]>0)
                    for v in set(G)-P:
                        if parent[v] in P:
                            c['child_larger_than_parent']+=1
                    cuts.append((set(G),R))
            for G,R in cuts:
                for v in seen-G:
                    assert abs(valuation(R,v))<=rest[v]
                    c['cross_checks']+=1

for f in known:
    check(f[2],{p:p**e for p,e in f.items() if p!=2},True)
for a in range(3,76):
    # Raise one seed exponent by a single copy supplied from outside, then
    # include one other generation. These examples need not be perfect.
    seed=factorint(2**a+1)
    X={p:p**(e+int(p==max(seed))) for p,e in seed.items()}
    for x in list(X.values()):
        for q,e in factorint(x+1).items():
            if q!=2 and q not in X:
                X[q]=q**e
    check(a,X,False)
print(c)
