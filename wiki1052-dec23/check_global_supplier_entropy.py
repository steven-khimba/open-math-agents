"""Finite tests for GlobalSupplierEntropy.md. No abc constant assumed."""
from ast import parse, literal_eval
from fractions import Fraction
from math import log2, prod, isclose
from pathlib import Path
from random import Random

known = literal_eval(next(x.value for x in parse(Path(__file__).with_name('check_height.py').read_text()).body
                          if hasattr(x, 'targets') and x.targets[0].id == 'known'))
partitions = cuts = 0
for e in known:
    X = {q:q**j for q,j in e.items()}
    assert prod(x+1 for x in X.values())==2*prod(X.values())
    payments = {q:{} for q in e}
    for v,x in X.items():
        t=x+1
        for q in X:
            b=1
            while t%q==0:
                t//=q
                b*=q
            if b>1: payments[q][v]=b
        assert t==1
    optional=[q for q in e if q!=2 and len(payments[q])==1]
    for mask in range(1<<len(optional)):
        partitions+=1
        outside={q for i,q in enumerate(optional) if mask>>i&1}
        S=set(e)-outside
        paths={}
        for v in e:
            path=[v]
            while path[-1] in outside:
                path.append(next(iter(payments[path[-1]])))
                assert len(path)<=len(e)
            paths[v]=path
        incoming=outgoing=delta=0
        for s in S:
            H=log2(X[s])
            J=H+(s==2)
            tree={v for v in e if paths[v][-1]==s}
            row=[(v,q,b) for q in S for v,b in payments[q].items() if v in tree]
            T=sum(log2(b) for v,q,b in row)
            assert isclose(T,H+sum(log2(1+1/X[v]) for v in tree))
            assert len(tree)<=H+2
            incoming+=sum(log2(b)*log2(J/log2(b)) for b in payments[s].values())
            outgoing+=sum(log2(b)*log2(T/log2(b)) for v,q,b in row)
            delta+=J*log2(J)-T*log2(T)
            keep=set()
            selected=charge=1
            smallest=2*X[s]+1
            for v,q,b in sorted(row,key=lambda item:item[2]//item[1],reverse=True):
                keep.update(paths[v])
                selected*=b
                charge*=b//q
                smallest=min(smallest,b)
                P=X[s]*prod(Fraction(X[u]+1,X[u]) for u in keep)
                assert P.denominator==1 and P%selected==0
                assert X[s]<P<=2*X[s] and (P-X[s])*smallest<=4*(H+2)*P
                assert prod(t for t in X if P%t==0)*charge<=P
                cuts+=1
        assert abs(incoming-outgoing-delta)<1e-10
print(len(known),'examples,',partitions,'partitions,',cuts,'prefix cuts passed')
rng=Random(1052)
for _ in range(10000):
    z=sorted([rng.random() for j in range(rng.randint(1,60))],reverse=True)
    A=max(sum(z[:i+1])+x for i,x in enumerate(z))
    z=[x/A for x in z]
    p=rng.choice([1.01,1.5,2,3,7])
    assert sum(x**p for x in z)<=1/(2**p-1)+1e-12
    r=rng.randint(1,15)
    assert sum(x*min(r,-log2(x)) for x in z)>=2-2**(1-r)-r*(1-sum(z))-1e-12
print('10000 synthetic moment and clipped entropy checks passed')
print('Three-supplier multiplier',3**(1/3)/(2**1.5-1)**(2/3))
