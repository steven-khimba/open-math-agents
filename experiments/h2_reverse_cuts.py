"""Check the predecessor product and uniqueness estimates on every subset."""
from itertools import combinations
from math import gcd, prod
from sympy import factorint


def check(n):
    rows = {p:p**e for p,e in factorint(n).items()}
    assert prod(x+1 for x in rows.values()) == 2*n
    odd = sorted(set(rows)-{2})
    t = {p:((rows[p]+1)&-(rows[p]+1)).bit_length()-1 for p in odd}
    cuts = {}
    pairs = triples = 0
    for size in range(1,len(odd)+1):
        for subset in combinations(odd,size):
            J = frozenset(subset)
            A = prod(rows[p]+1 for p in J)
            P = 2*prod(rows[p] for p in J)
            c = gcd(A,P)
            A,P = A//c,P//c
            S = sum(t[p] for p in J)-1
            G = A>>S
            assert G%2 and G<<S==A
            f = P-A
            cuts[J] = f
            if size == 1:
                continue
            d = {p:cuts[J-{p}] for p in J}
            g = {p:gcd(P,rows[p]) for p in J}
            # Individual outgoing contributions can overlap in prime support.
            # Compute actual packets from the complement instead.
            W = {p:prod(q**e for q,e in factorint(rows[p]+1).items()
                        if q != 2 and q not in J) for p in J}
            assert prod(W.values()) == G
            for p in J:
                assert (d[p]*W[p]<<t[p])*g[p] == P+rows[p]*f
                assert (rows[p]+1)**2*d[p] > 2**S
            for i,j in combinations(J,2):
                pairs += 1
                K = P//(g[i]*g[j])
                M = max(d[i],d[j])
                assert (d[i]*d[j]*W[i]*W[j]<<(t[i]+t[j])) > P*K
                assert S <= 4+2*M.bit_length()+4*M*M*(8*M*M).bit_length()
            for group in combinations(J,3):
                triples += 1
                assert 2*prod(d[p] for p in group) > 2**S
    print(n,pairs,triples)


for n in (6,60,90,87360,146361946186458562560000):
    check(n)


def decide(n,M):
    """Return a witnessing order of bases or None. Input is a known solution."""
    from functools import lru_cache
    rows = {p:p**e for p,e in factorint(n).items() if p != 2}

    @lru_cache(None)
    def defect(J):
        P = 2*prod(rows[p] for p in J)
        A = prod(rows[p]+1 for p in J)
        return (P-A)//gcd(P,A)

    @lru_cache(None)
    def solve(J):
        if not J:
            return ()
        if defect(J) > M:
            return None
        for p in sorted(J):
            order = solve(J-{p})
            if order is not None:
                return order+(p,)
        return None

    J = frozenset(rows)
    tail = []
    while len(J) >= 3+(M*M-1).bit_length():
        if defect(J)>M:
            return None
        options = [p for p in J if defect(J-{p})<=M]
        assert len(options)<=1
        if not options:
            return None
        tail.append(options[0])
        J = J-{options[0]}
    order = solve(J)
    return None if order is None else order+tuple(reversed(tail))


for n,opt in ((6,1),(60,1),(90,2),(87360,3),(146361946186458562560000,2389)):
    order = decide(n,opt)
    assert order is not None and set(order) == set(factorint(n))-{2}
    for size in range(1,len(order)+1):
        powers = [p**factorint(n)[p] for p in order[:size]]
        A,P = prod(x+1 for x in powers),2*prod(powers)
        assert P-A <= opt*gcd(P,A)
    if opt>1:
        assert decide(n,opt-1) is None
    print(opt,order)
