"""A rooted tree of primes 1 modulo 8, for either parity of v2(E)."""
from quartic_rows import prime,bit,qbit,prod,rank
from itertools import combinations
def check(a,P,R,H,odd):
    O=[a]+P+R
    assert len(set(O+H))==len(O+H) and all(prime(q) for q in O+H)
    assert a%8==3 and all(q%8==3 for q in R) and len(R)%2==0
    assert all(p%8==1 for p in P) and 2 not in H
    assert all(not bit(q,p) for p in P for q in R)
    tree=[(p,q) for p,q in combinations([a]+P,2) if bit(p,q)]
    reached={a}
    for _ in P:
        for p,q in tree:
            if p in reached or q in reached:reached.update((p,q))
    if len(reached)!=1+len(P) or len(tree)!=len(P):return False
    rows=[[qbit(q,p) for q in R]+[bit(q,p) for q in H]+([qbit(2,p)] if odd else []) for p in P]
    base=[v[:len(R)+len(H)] for v in rows]
    if rank(base)!=len(R)+len(H):return False
    if odd and rank(rows)!=len(R)+rank([v[len(R):] for v in rows]):return False
    if any(q%4==1 and not bit((2 if odd else 1)*prod(O),q) for q in H):return False
    print('odd' if odd else 'even',a,P,R,H,'edges',tree,'rows',rows)
    return True
cases=[(3,[17,89,257,1481],[1123,1699],[1913]),
       (3,[17,73,409,937],[1259,4523],[463]),
       (3,[17,89,257],[307,523],[11]),
       (3,[17,89],[179,307],[])]
if __name__=='__main__':
    for i,case in enumerate(cases):
        assert check(*case,False)
        assert check(*case,True)==(i<3)
