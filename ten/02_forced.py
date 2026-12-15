"""Count all orderings below a fixed cap, independently of the minimax recurrence."""
from functools import lru_cache
from math import gcd,prod
from itertools import combinations
rows=(3,7,11,13,19,37,79,109,157,313,625)
assert prod(rows)*2**18==146361946186458562560000
assert prod(x+1 for x in rows)*(2**18+1)==2**19*prod(rows)
def defect(S):
    D=2*prod(S)
    A=prod(p+1 for p in S)
    return (D-A)//gcd(D,A)
@lru_cache(None)
def ways(S,cap):
    if defect(S)>cap:return 0
    if not S:return 1
    return sum(ways(S[:i]+S[i+1:],cap) for i in range(len(S)))
cap=2389
assert ways(rows,cap-1)==0 and ways(rows,cap)==2348
peak=[S for k in range(12) for S in combinations(rows,k) if defect(S)==cap]
assert peak==[tuple(x for x in rows if x not in (109,37))]
print('cap',cap-1,'orders',ways(rows,cap-1),'cap',cap,'orders',ways(rows,cap))
print('unique peak',peak[0])
S=rows
forced=[]
while S:
    opts={p:ways(S[:i]+S[i+1:],cap) for i,p in enumerate(S)}
    live={p:c for p,c in opts.items() if c}
    print('defect',defect(S),'next deletions and order counts',live)
    if len(live)>1:break
    x,=live
    forced.append(x)
    S=tuple(y for y in S if y!=x)
assert forced==[109,37] and sum(live.values())==2348
