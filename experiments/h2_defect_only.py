"""Optimise the maximum prefix defect and check last-transfer estimates."""
from math import prod
from sympy import factorint


def check(n):
    powers = factorint(n)
    X = {p:p**e for p,e in powers.items()}
    keys = sorted(set(X)-{2})
    edges = {(p,q):q**e for p,x in X.items() for q,e in factorint(x+1).items() if q!=2}
    assert prod(x+1 for x in X.values()) == 2*n
    costs = {p:((X[p]+1)&-(X[p]+1)).bit_length()-1 for p in keys}
    cuts = {}
    best = {0:(0,[])}
    cases = [0,0,0]
    for mask in range(1,1<<len(keys)):
        low = {p for i,p in enumerate(keys) if mask>>i&1}
        s = sum(costs[p] for p in low)-1
        F = prod(w for (p,q),w in edges.items() if p in low and q not in low)
        O = prod(w for (p,q),w in edges.items() if p not in low and q in low)
        d = O-(F<<s)
        assert d>0
        cuts[mask] = s,F,O,d
        if len(low)==1:
            assert O == 2*d+1
        candidates = []
        for i,p in enumerate(keys):
            if p not in low:
                continue
            prev = mask^(1<<i)
            old,order = best[prev]
            candidates.append((max(old,d),order+[p]))
            if not prev:
                continue
            u,G,P,f = cuts[prev]
            M = max(f,d)
            B = prod(edges.get((q,p),1) for q in low-{p})
            R = O*B//X[p]
            assert O <= (M+1)*P**2
            if G==1 or F!=1:
                continue
            assert B==G and R == (f<<costs[p])-B*d
            if powers[p]==1:
                cases[0]+=1
                D = (X[p]+1)>>costs[p]
                assert f == (1<<u)+D*d
            else:
                cases[1 if powers[p]==2 else 2]+=1
                assert (R*p)**3 <= (2*M)**3*O**2
                assert (2*d*R*p)%prod(factorint(2**s*d*O))==0
        best[mask] = min(candidates)
    value,order = best[mask]
    sequence = [cuts[sum(1<<keys.index(p) for p in order[:j])][3]
                for j in range(1,len(order)+1)]
    assert max(sequence)==value and sequence[-1]==1
    print(n, 'optimum',value,'last transfers',cases,'order',order,'defects',sequence)


if __name__ == '__main__':
    for n in (6,60,90,87360,146361946186458562560000):
        check(n)
