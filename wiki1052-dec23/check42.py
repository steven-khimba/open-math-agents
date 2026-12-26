"""Finite forest controls on the known examples."""
from fractions import Fraction as Q
from math import prod,gcd
from itertools import product
from sympy import factorint
def run(n):
    f=factorint(n)
    X={p:int(p**e) for p,e in f.items() if p!=2}
    assert prod(x+1 for x in X.values())*(2**f[2]+1)==2*n
    tests=cuts=0
    for p in X:
        targets=[v for v in X if v!=p]
        choices=[[None]+[u for u in X if (X[u]+1)%v==0] for v in targets]
        for preds in product(*choices):
            parent=dict(zip(targets,preds))
            reached={p}
            while True:
                add={v for v in targets if parent[v] in reached}-reached
                if not add: break
                reached|=add
            V=sorted(reached-{p})
            if any(parent[v]!=None for v in set(targets)-reached):continue
            children={u:[v for v in V if parent[v]==u] for u in reached}
            P={v:gcd(X[v],X[parent[v]]+1) for v in V}
            I={v:X[v]//P[v] for v in V}
            C=(X[p]+1)//prod(P[v] for v in children[p])
            assert C%2==0
            for values in product(*(range(factorint(X[v]+1).get(p,0)+1) for v in V)):
                h=dict(zip(V,values))
                b=int(f[p])-sum(values)
                O={v:(X[v]+1)//(p**h[v]*prod(P[w] for w in children[v])) for v in V}
                assert b>=0 and all(x%2==0 for x in O.values())
                def poly(v):
                    sub=[poly(w) for w in children[v]]
                    J=prod(j for _,j in sub)
                    terms=[(h[v]+sum(a for a,c in t),O[v]*prod(c for a,c in t)) for t in product(*(r for r,_ in sub))]
                    terms.append((0,-J))
                    assert sum(c*p**a for a,c in terms)==P[v]*J*I[v]
                    return terms,J*I[v]
                terms=[(sum(a for a,c in t),C*prod(c for a,c in t)) for t in product(*(poly(v)[0] for v in children[p]))]
                ii,oo=prod(I.values()),prod(O.values())
                assert sum(c*p**a for a,c in terms)==ii*(1+X[p])
                terms.append((0,-ii))
                for j in sorted({a for a,c in terms}|{int(f[p])})[1:]:
                    low=sum(c*p**a for a,c in terms if a<j)
                    assert low%2 and low%p**j==0
                tests+=1
                for subset in product([False,True],repeat=len(V)):
                    A={v for v,flag in zip(V,subset) if flag}
                    if any(parent[v] in A for v in set(V)-A):continue
                    lhs=Q(p**b*ii,C*oo)*prod(Q(X[v]+1,X[v]) for v in A)
                    rhs=Q(p**(b+sum(h[v] for v in A))*prod(I[v] for v in set(V)-A),C*prod(O[v] for v in set(V)-A)*prod(P[v] for v in A if parent[v] not in A))
                    assert lhs==rhs<1
                    cuts+=1
    print(n,tests,cuts)
for n in (6,60,90,87360,146361946186458562560000):run(n)
