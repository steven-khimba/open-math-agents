"""Stress-test simultaneous pruning with deliberately tight finite budgets."""
from collections import defaultdict, deque
from math import isqrt, prod
from replay import factor

def prime(m):
    return m>=2 and all(m%d for d in range(2,isqrt(m)+1))

def divisors(n):
    ds=[1]
    for q,e in factor(n).items():
        ds += [d*q**i for d in ds for i in range(1,e+1)]
    return ds

def test(X,Y,loss):
    # Synthetic prime bands. No unitary perfection assumed.
    S={p for p in range(X,2*X) if prime(p)}
    F=defaultdict(set)
    inc=defaultdict(list)
    for p in sorted(S):
        for d in divisors(p+1):
            if d*Y>2*X: continue
            for typ in range(1+int(prime((p+1)//d))):
                F[d,typ].add(p)
                inc[p].append((d,typ))
    R=S.copy()
    b={j:X//(j[0]*loss) for j in F}
    queue=deque(j for j in F if len(F[j])<=b[j])
    paid=set()
    while queue:
        j=queue.popleft()
        if not F[j]: continue
        assert j not in paid and len(F[j])<=b[j]
        paid.add(j)
        for p in sorted(F[j]):
            R.remove(p)
            for i in inc[p]:
                F[i].remove(p)
                if len(F[i])==b[i]: queue.append(i)
    assert len(S)-len(R)<=sum(b[j] for j in paid)
    for p in R:
        for j in inc[p]:
            d,t=j
            assert len(F[j])>b[j]
            assert p in F[j] and F[j]<=R
            if t: assert all(prime((x+1)//d) for x in F[j])
    swaps=sum(len(F[j])*(len(F[j])-1) for j in F if j[1])
    print(X,Y,loss,len(S),len(R),len(paid),swaps)
    return 0<len(R)<len(S) and swaps>0

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    print('X Y loss initial retained paid ordered_swaps')
    assert sum(test(8192,64,L) for L in (8,12,16,24,32,48,64,96,128))>=2
