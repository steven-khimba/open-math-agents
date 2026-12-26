from itertools import combinations
if not __debug__: raise RuntimeError
def v(n): return (n&-n).bit_length()-1
def G(p,s): return (p**(s*s)+1)//(p**s+1)
tests=0
for p in range(3,120,4):
    R=range(3,80,4)
    V={s:G(p,s) for s in R}
    for r,s in combinations(R,2):
        assert v(V[r]-V[s])==v(r-s)
        tests+=1
print(tests,'exponent differences')
tests=0
for s in range(3,70,4):
    R=range(3,112,4)
    V={p:G(p,s) for p in R}
    for x,y in combinations(R,2):
        assert v(V[x]-V[y])==v(x-y)
        tests+=1
print(tests,'base differences')
