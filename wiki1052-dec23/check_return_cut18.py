"""Finite flow accounting only, including cuts inside cycles."""
from math import log2, prod
from collections import defaultdict, deque
from itertools import product
from sympy import factorint, n_order

def check(H, edges, source, cut):
    w=defaultdict(float,edges)
    starts=defaultdict(float,source)
    sinks=defaultdict(float)
    labelled=defaultdict(float)
    for u in H:
        assert abs(H[u]-starts[u]-sum(t for (v,j),t in edges.items() if j==u))<1e-8
        sinks[u]=H[u]-sum(t for (i,v),t in edges.items() if i==u)
        assert sinks[u]>=-1e-8
    for (u,r),t in cut.items():
        w[u,r]-=t
        assert w[u,r]>=-1e-8
        starts[r]+=t
        labelled[u]+=t
    length=paid=0
    for s in H:
        while starts[s]>1e-8:
            queue=deque([s]); prev={s:None}
            while queue:
                u=queue.popleft()
                if max(sinks[u],labelled[u])>1e-10: break
                for v in H:
                    if v not in prev and w[u,v]>1e-10:
                        queue.append(v); prev[v]=u
            else: raise AssertionError("trapped supply")
            end=labelled if labelled[u]>1e-10 else sinks
            path=[]; v=u
            while v!=s:
                path.append((prev[v],v)); v=prev[v]
            t=min([starts[s],end[u]]+[w[e] for e in path])
            length+=t*(1+len(path))
            paid+=t*(end is labelled)
            starts[s]-=t; end[u]-=t
            for edge in path: w[edge]-=t
    assert abs(paid-sum(cut.values()))<1e-7
    assert abs(length+sum(w.values())-sum(H.values()))<1e-7
    assert min(w.values(),default=0)>-1e-7
    return sum(w.values())>1e-7

count=cycles=forbidden=0
for n in [6,60,90,87360,146361946186458562560000]:
    X={int(p):int(p**e) for p,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    fac={u:factorint(x+1) for u,x in X.items()}
    H={u:log2(x) for u,x in X.items() if u!=2}
    M={(u,v):float(k)*log2(v) for u in H for v,k in fac[u].items() if v!=2}
    S={v:float(k)*log2(v) for v,k in fac[2].items()}
    choices=[edge for edge in M if edge[1] in S]
    for u,v in choices:
        d=n_order(2,v)//2
        forbidden+=int((2*d*(2 if d%4==0 else 1))%n_order(u,v)!=0)
    for mask in product([0,0.5,1],repeat=len(choices)):
        cut={e:x*M[e] for e,x in zip(choices,mask)}
        cycles+=check(H,M,S,cut); count+=1
print(count,'real flow cuts,',forbidden,'finite order exceptions,',cycles,'residual circulations')
for amounts in product([1,2,3],repeat=3):
    M={(i,(i+1)%3):amounts[i] for i in range(3)}
    S={i:3 for i in range(3)}
    H={i:3+amounts[i-1] for i in range(3)}
    for mask in product([0,0.5,1],repeat=3):
        cycles+=check(H,M,S,{e:x*M[e] for e,x in zip(M,mask)})
        count+=1
print(count,'total cases including synthetic cycles,',cycles,'residual circulations')
