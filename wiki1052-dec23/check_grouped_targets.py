"""Finite combinatorial checks, with no arithmetic assumptions."""
from itertools import combinations
from functools import reduce
from operator import or_
from random import Random

def matching(rows):
    owner = {}
    def augment(i,seen):
        for q in range(rows[i].bit_length()):
            if (rows[i] >> q) & 1 and q not in seen:
                seen.add(q)
                if q not in owner or augment(owner[q],seen):
                    owner[q] = i
                    return True
        return False
    for i in range(len(rows)):
        augment(i,set())
    return owner

def verify(rows,K):
    matched = matching(rows)
    t = len(matched)
    blocks = [0]*K
    for j,q in enumerate(matched):
        blocks[j%K] |= 1<<q
    L = (t+K-1)//K
    assert all(mask.bit_count()<=L for mask in blocks)
    free = [x for i,x in enumerate(rows) if i not in matched.values()]
    codes = set()
    for i,x in enumerate(free):
        assert (x & reduce(or_,blocks,0)) == x
        for b,mask in enumerate(blocks):
            if all((x & mask) & ~y for y in free[:i]):
                code = (b,x & mask)
                assert code not in codes
                codes.add(code)
                break
        else:
            raise AssertionError('no fresh block')
    assert len(rows) <= t + K * 2**L
    return len(codes)

rng = Random(1052)
checks = codes = 0
for K in (1,2,3,4):
    for t in range(1,13):
        for trial in range(25):
            rows = []
            for x in rng.sample(range(1,1<<t),min(24,(1<<t)-1)):
                if all(x & ~reduce(or_,J,0) for J in combinations(rows,min(K,len(rows)))):
                    rows.append(x)
            codes += verify(rows,K)
            checks += 1
print({'ordered families':checks,'distinct codes checked across families':codes})

# Distinct quadratic graphs intersect in at most two points.
# Hence no K of them cover another if 2*K < p.
for K,p in [(1,3),(2,5),(3,7),(4,11)]:
    rows = [sum(1<<(p*x+(a*x*x+b*x+c)%p) for x in range(p))
            for a in range(p) for b in range(p) for c in range(p)]
    assert max((x&y).bit_count() for x,y in combinations(rows,2)) == 2
    assert 2*K < p
    cnt = verify(rows,K)
    assert cnt >= p**3-p**2
    print({'blocks':K,'prime':p,'graphs':len(rows),'unmatched codes':cnt})
