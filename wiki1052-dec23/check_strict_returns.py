"""Overcount whole-power returns. Ignore repeated bases and abundance."""
from functools import lru_cache
from sympy import factorint, primerange

@lru_cache(None)
def factors(n):
    return tuple((int(q), int(v)) for q,v in factorint(n).items() if q!=2)

cases = positive = 0
hits = set()
for p in primerange(3, 101):
    @lru_cache(None)
    def below(x, threshold):
        if x < 2*p**threshold-1:
            return 0
        total = 0
        for q,v in factors(x+1):
            if q==p:
                if v>=threshold:
                    total += v
            else:
                total += below(q**v, threshold)
        return total
    for e in range(2, 13):
        for t in range(1,e):
            cases += 1
            j = below(p**e,t)
            if j:
                positive += 1
                if j+t>=e:
                    hits.add((p,e,t,j))
    below.cache_clear()
print(cases,'threshold tests,',positive,'with returns')
print('exceptions (p,e,threshold,returned)',sorted(hits))
assert hits == {(3,2,1,1),(7,2,1,1)}
