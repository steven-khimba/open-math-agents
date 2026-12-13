"""Directed Legendre-symbol obstruction for arbitrary numbers of even exceptions."""
from quartic_rows import rank,bit,prime,prod,combinations
def split(a,P,H):
    D=a*prod(P)
    U=[q for q in H if bit(D,q)]
    return U,[q for q in H if q not in U]
def test(a,P,H):
    O=[a]+P
    if not (a%8==3 and all(p%8==1 for p in P) and all(q%8==3 for q in H)):return False
    if len(set(O+H))!=len(O+H) or not all(prime(q) for q in O+H):return False
    edges=[(p,q) for p,q in combinations(O,2) if bit(p,q)]
    reach={a}
    for _ in P:
        for i,j in edges:
            if i in reach or j in reach:reach.update((i,j))
    if len(edges)!=len(P) or len(reach)!=len(O):return False
    U,V=split(a,P,H)
    def dimension(Q):return rank([[bit(q,p) for q in Q] for p in P])
    return dimension(U)+dimension(V)==dimension(H) and all(bit(v,u) for u in U for v in V)
examples=[(3,[],[19,43,179,227]),(3,[17],[19,43,179,211]),(3,[17,89],[67,307,43,139])]
if __name__=='__main__':
    for a,P,H in examples:
        assert test(a,P,H)
        print(a,P,'U,V',split(a,P,H),'rank',rank([[bit(q,p) for q in H] for p in P]),'columns',len(H))
