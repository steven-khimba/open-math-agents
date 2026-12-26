from itertools import product
from fractions import Fraction as F
N=16
weights=[F(2,3**(i+1)) for i in range(N+1)]
previous=10
for bits in product([0,1],repeat=N):
    t=sum(w for b,w in zip(bits,weights) if b)
    largest=weights[(bits+(0,)).index(0)]
    bound=4-3*t+2*largest
    assert previous>=bound>=F(16,3)*(1-t)+t
    if t<F(2,3): assert bound>=F(13,3)
    if t<F(2,9): assert bound>=5
    previous=bound
print(2**N,'bad-index patterns passed')
# Exact arithmetic in Z[X]/(X^2-X+C). Pair (r,s) represents r+sX.
tests=0
for C in range(2,402,2):
    def mul(a,b):
        r,s=a
        t,u=b
        return r*t-C*s*u,r*u+s*t+s*u
    v=0,1
    for i in range(6):
        v=mul(mul(v,v),v)
        assert (2*v[0]+v[1])%(1-3*C)==0
        assert mul(v,v)[1]!=v[1]
        tests+=1
print(tests,'nonreal earlier-mark residues passed')
