"""Odd prime support in subgroups of a fixed residue group."""
from itertools import combinations
from math import gcd,prod
def test(gens,L,W):
    assert pow(2,L+4,W)==16 and all(pow(g,L,W)==1 for g in gens)
    H={1}
    for g in gens:
        H={x*pow(g,j,W)%W for j in range(L) for x in H}
    H|={-x%W for x in H}
    # Divide by one signed odd term. The other lies in H, as does the odd ratio on the left.
    T={pow(2,j,W)*x%W for j in range(4,L+4) for x in H}
    return len(H),sum((1+y)%W in T for y in H)
if __name__=='__main__':
    W=16*9*25*7*11*13*31*61
    primes=[q for q in range(59,101) if W%q and all(q%i for i in range(2,11) if i<q)]
    for pair in combinations(primes,2):print(pair,*test(pair,60,W))
