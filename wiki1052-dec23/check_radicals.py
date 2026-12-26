"""Exact controls for LayerRadicals.md. Only the five listed examples are UPNs."""
from ast import Assign, literal_eval, parse
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, gcd, prod
from pathlib import Path
from sympy import factorint
known = literal_eval(next(x.value for x in parse(Path('check_height.py').read_text()).body
                          if isinstance(x, Assign) and x.targets[0].id == 'known'))
c=Counter()

def val(x,q):
    if isinstance(x,F):
        return val(x.numerator,q)-val(x.denominator,q)
    e=0
    while x%q==0:
        e+=1
        x//=q
    return e

def check(a,X,real):
    Y=2**a+1
    outputs={p:factorint(t+1) for p,t in {2:2**a,**X}.items()}
    assert set(outputs[2])<=set(X)
    bases=set().union(*outputs.values())-{2}
    inc={q:{p:f[q] for p,f in outputs.items() if q in f} for q in bases}
    for q in X:
        deficit=val(X[q],q)-sum(inc[q].values())
        if real: assert deficit==0
        if deficit<0: return
        for i in range(deficit): inc[q][-1-i]=1
    c['known' if real else 'synthetic']+=1
    optional=sorted(q for q in X if len(inc[q])>1)
    for mask in range(1<<len(optional)):
        Q=(bases-set(X))|{q for i,q in enumerate(optional) if mask>>i&1}
        targets=sorted(bases-Q)
        choices=[[p for p,v in inc[q].items() if v==max(inc[q].values())] for q in targets]
        for values in product(*choices):
            parent=dict(zip(targets,values))
            rest={q:val(X[q],q)-max(inc[q].values()) for q in targets}
            A=a&-a
            seen=set()
            for l in sorted([p for p,k in factorint(a//A).items() for _ in range(k)],reverse=True):
                g=A
                A*=l
                layer=(2**A+1)//(2**g+1)
                exceptional=gcd(layer,2**g+1)
                roots=[q for q in factorint(layer//exceptional) if q in Q or parent[q]==2]
                G=list(roots)
                origin={q:q for q in G}
                for v in G:
                    assert v not in seen
                    seen.add(v)
                    for w in targets:
                        if parent[w]==v:
                            G.append(w)
                            origin[w]=origin[v]
                for K in (0,1,2,3,4):
                    D=factorial(K)
                    weights={}
                    for v in G:
                        q=origin[v]
                        e=val(X[q],q)
                        weights[v]=D if q not in Q else (D*val(layer,q)//e if e<=K else 0)
                        if 0<weights[v]<D:
                            c['fractional vertices']+=1
                            c['fractional descendants']+=int(q!=v)
                    R=F(layer,2**(A-g))**D*prod(F(X[v]+1,X[v])**weights[v] for v in G)
                    c['weighted systems']+=1
                    for q in Q:
                        expected=0 if weights.get(q,0) else D*val(layer,q)
                        expected+=sum(weights[v]*outputs[v].get(q,0) for v in G)
                        assert val(R,q)==expected>=0
                    for q in targets:
                        assert abs(val(R,q)-D*val(exceptional,q))<=D*rest[q]
                    if K==0:
                        assert all(weights[v]==0 for v in G if origin[v] in Q)
    return True

for f in known:
    check(f[2],{p:p**e for p,e in f.items() if p!=2},True)
for a in range(3,76):
    # Extra root copies supplied externally. Other outputs terminate outside
    # unless one further generation is kept. Skip inconsistent local inputs.
    seed=factorint(2**a+1)
    for extra in (1,2):
        X={p:p**(e+extra*int(p==max(seed))) for p,e in seed.items()}
        check(a,X,False)
        for x in list(X.values()):
            for q,e in factorint(x+1).items():
                if q!=2 and q not in X:
                    X[q]=q**e
        check(a,X,False)
for y,t in product(range(1,151),range(1,16)):
    tau=F(t,16)
    A=1
    total=F()
    for b in (3,3,5,7,3,11,3,3,5,3):
        A*=b
        if y<tau*A:
            total+=F(y,A)
    assert total<=3*tau/2
    c['geometric sums']+=1
print(dict(c))
