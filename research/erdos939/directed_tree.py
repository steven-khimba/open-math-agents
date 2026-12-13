"""Path intersections for the two odd square roots. The prime 2 is not a vertex."""
from directed import split,examples
from quartic_rows import bit,prime,prod,combinations
def graph(a,P,H):
    O=[a]+P
    if not (a%8==3 and all(p%8==1 for p in P) and all(q%8==3 for q in H)):return
    if len(set(O+H))!=len(O+H) or not all(prime(q) for q in O+H):return
    edges=[(p,q) for p,q in combinations(O,2) if bit(p,q)]
    if len(edges)!=len(P):return
    path={a:0}
    for _ in P:
        for i,(p,q) in enumerate(edges):
            if (p in path)!=(q in path):
                if q in path:p,q=q,p
                path[q]=path[p]^(1<<i)
    if len(path)!=len(O):return
    U,V=split(a,P,H)
    labels={}
    for q in H:
        labels[q]=0
        for p in P:
            if bit(q,p):labels[q]^=path[p]
    adj={q:set() for q in H}
    for u in U:
        for v in V:
            if bit(v,u)==(labels[u]&labels[v]).bit_count()%2:
                adj[u].add(v);adj[v].add(u)
    return labels,adj
def survivors(a,P,H):
    G=graph(a,P,H)
    assert G is not None
    labels,adj=G
    active=[q for q in H if adj[q]]
    for n in range(2,len(active)+1,2):
        for J in combinations(active,n):
            if any(len(adj[q].intersection(J))%2==0 for q in J):continue
            xor=0
            for q in J:xor^=labels[q]
            if not xor:yield J
if __name__=='__main__':
    for a,P,H in examples:
        print(a,P,H,graph(a,P,H),list(survivors(a,P,H)))
