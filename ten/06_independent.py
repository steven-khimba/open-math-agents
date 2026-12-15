"""Independent jump enumeration and nearest-grid inequalities for #6."""
from math import gcd
from itertools import combinations
K=192
B=160
def admissible(n):
    return all(pow(base,n,n)==base%n for base in (2,3,5))
def completions(p):
    stack=[p]
    while stack:
        r=stack.pop()
        # If there is no further mark through K, this is the one cell.
        yield r<<(K-r.bit_length())
        for cost in range(1,K-r.bit_length()+1):
            t=(r<<cost)-1
            if admissible(t):stack.append(t)
families=[list(completions(2**e-1)) for e in range(3,K+1) if admissible(2**e-1)]
families.extend([[2**K],[2**K]])
print('jump counts',list(map(len,families)),flush=True)
for C,D in [(4,3),(8,5)]:
    N=C*2**(B+K*2)
    checked=0
    for A,Z in combinations(families,2):
        for x in A:
            for y in Z:
                # The last integer at or below the upper end must lie below the lower end.
                h=min(2**(B+1)-1,N//(D*(x-1)*(y-1)))
                assert h*D*x*y<N
                checked+=1
    print(C,D,checked,'strict exclusions')
