"""Finite cut identity and retained-edge counts only. No height conjecture test."""
from math import log2, prod
from collections import defaultdict
from itertools import product
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")

def check(H,M,S,W,L,eps,K):
    out=defaultdict(list)
    for (u,v),weight in M.items():
        out[u].append((weight,v))
    tau={u:H[u]-sum(t for t,v in out[u]) for u in H}
    assert min(tau.values())>=-1e-8
    for v in H:
        assert abs(S.get(v,0)+sum(x for (u,r),x in M.items() if r==v)-H[v])<1e-8
    U=set(W)
    layers=[]
    for depth in range(L):
        new={v for u in U for x,v in out[u] if x>=eps*H[u]}-U
        layers.append((sum(H[u] for u in new),depth,U))
        U=U|new
    frontier,depth,U=min(layers)
    total=sum(H.values())
    assert frontier<=total/L+1e-7
    entering=sum(S.get(u,0) for u in U)+sum(x for (u,v),x in M.items() if u not in U and v in U)
    leaving=sum(x for (u,v),x in M.items() if u in U and v not in U)
    sinks=sum(tau[u] for u in U)
    assert abs(entering-leaving-sinks)<1e-7
    returns=sum(x for (u,v),x in M.items() if u in U and v in W and x>=eps*H[u])
    tail=sum(x for u in U for x,v in sorted(out[u],reverse=True)[K:] if x<eps*H[u] and (v not in U or v in W))
    assert sum(H[u] for u in W)<=sinks+returns+frontier+tail+eps*K*total+1e-7
    return int(returns>0),int(tail>0)

cases=returns=tails=0
for n in [6,60,90,87360,146361946186458562560000]:
    X={int(p):int(p**e) for p,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    fac={u:factorint(x+1) for u,x in X.items()}
    H={u:log2(x) for u,x in X.items() if u!=2}
    M={(u,v):float(k)*log2(v) for u in H for v,k in fac[u].items() if v!=2}
    S={v:float(k)*log2(v) for v,k in fac[2].items()}
    sets=[{u for u in H if factorint(n)[u]>=j} for j in range(1,11)]
    sets+=[{u} for u in H]
    for W,L,eps,K in product(sets,range(1,6),[.05,.2,.4,.6,.8],[0,1,2,3]):
        r,t=check(H,M,S,W,L,eps,K)
        cases+=1; returns+=r; tails+=t
print(cases,'cuts verified;',returns,'with heavy internal returns;',tails,'with nonzero selected tail')
