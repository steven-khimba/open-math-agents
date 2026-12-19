"""Exact checks for Coding.md on all rooted, internally reachable subsets."""
from fractions import Fraction
from itertools import combinations
from math import lcm, prod
from replay import factor

seen = {}
def test(n):
    f = factor(n)
    X = {p:p**e for p,e in f.items()}
    assert prod(x+1 for x in X.values()) == 2*n
    a = {p:factor(x+1) for p,x in X.items()}
    odd = sorted(set(f)-{2})
    count = whole = cyclic = 0
    for m in range(1,len(odd)+1):
        for S in combinations(odd,m):
            for r in S:
                order, parent = [], {}
                def visit(i):
                    order.append(i)
                    for j in S:
                        if j not in order and j in a[i]:
                            parent[j] = i
                            visit(j)
                visit(r)
                if len(order)!=m:
                    continue
                count += 1
                M = {(i,j):Fraction(a[i].get(j,0), f[j]) for i in S for j in S}
                d = {j:lcm(*(M[i,j].denominator for i in S)) for j in S}
                D = prod(d.values())
                w = {r:Fraction(1)}
                for j in order[1:]:
                    w[j] = w[parent[j]]*M[parent[j],j]
                assert all(1 <= D*v <= D and (D*v).denominator==1 for v in w.values())
                for j in order:
                    assert sum(M[i,j] for i in S)<=1
                C = {i:prod(p**e for p,e in a[i].items() if p!=2 and p not in S) for i in S}
                t = {i:a[i][2] for i in S}
                assert prod((2**t[i]*C[i])**int(D*w[i]) for i in S) < (2*X[r])**D
                code = tuple((t[i],C[i],tuple(M[i,j] for j in order)) for i in order)
                values = tuple(X[i] for i in order)
                assert seen.setdefault(code,values)==values
                cyclic += any(M[i,r] for i in S)
                if D==1:
                    whole += 1
                    assert not any(M[i,r] for i in S)
                    for v in set(S)-set(parent.values()):
                        assert 4*X[r] > 2**m * X[v]
    print(n, count, 'rooted subsets,',whole,'integral,',cyclic,'with return to root')
    return count

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    print(sum(test(n) for n in [6,60,90,87360,146361946186458562560000]),'checks,',len(seen),'distinct codes')
