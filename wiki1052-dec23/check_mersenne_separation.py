from itertools import combinations
from math import prod
if not __debug__:
    raise RuntimeError("Enable assertions")
def v(x):
    assert x
    return (x&-x).bit_length()-1
indices=[2,3,5,7,13,17,19,31,61,89,107,127]
def check(n):
    seen={}
    for mask in range(1<<len(indices)):
        I=[i for k,i in enumerate(indices) if mask>>k&1]
        r=prod(2**i-1 for i in I)%(1<<n)
        sig=(len(I)%2,tuple(i for i in I if i<n))
        assert seen.setdefault(r,sig)==sig
    return len(seen)
print('distinct residues',[(n,check(n)) for n in (3,6,12,32,90,128)])
def F(p,l): return (p**l+1)//(p+1)
count=0
for p,q in combinations(range(3,128,4),2):
    for l in range(7,128,4):
        assert v(F(p,l)-F(q,l))==v(p-q)
        for h in range(3,l,4):
            assert v(F(q,l)-F(q,h))==v(l-h)
            count+=1
print(count,'valuation tests passed')
