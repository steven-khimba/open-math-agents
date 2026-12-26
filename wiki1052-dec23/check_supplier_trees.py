"""Finite checks for the thinning identity, order tests and numerical margins."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from sympy import primerange
if not __debug__: raise RuntimeError("Enable assertions")
# log 4 < 7/5 via exp(7/5)>4.
from math import factorial
assert sum(F(7,5)**k/factorial(k) for k in range(8))>4
assert F(55,100)*F(3,4)-F(7,5)/8-F(1,10)>F(13,100)
assert sum(F(4**k,factorial(k)) for k in range(10))>F(6*100,14)
assert F(15,100)*F(75,100)>F(1,10)
assert F(1,100)<F(1,16)
assert F(1,100)+1-F(1,4)+F(477,1000)/4<F(88,100)

tests=0
for j in range(6):
    k=1<<j
    R=[r for r in primerange(3,3000) if r%(2*k)==1][:6]
    assert len(R)==6
    roots={r:{a for a in range(1,r) if pow(a,k,r)==r-1} for r in R}
    assert all(len(roots[r])==k for r in R)
    for r in R:
        for a in roots[r]:
            for m in (1,3,7,9):
                assert pow(a,m*k,r)==r-1
    for M in (1,2,8,64):
        P=[p for p in primerange(4000,8000) if (p-1)%M==0]
        hits=[{r for r in R if p%r in roots[r]} for p in P]
        lhs=sum(F(1,4**len(A)) for A in hits)
        total=F(0)
        euler=F(0)
        for t in range(len(R)+1):
            for subset in combinations(R,t):
                mass=F(3**t,4**len(R))
                total+=mass*sum(A.isdisjoint(subset) for A in hits)
                euler+=mass*prod(1-F(k,r-1) for r in subset)
        assert total==lhs
        assert euler==prod(1-F(3*k,4*(r-1)) for r in R)
        tests+=1
print(tests,'progression and exponent combinations, exact thinning and Euler averages')
print('order tests, root counts and numerical margins passed')
# Extra exits. Use small finite bands and arbitrary power-of-two exponents.
assert sum(F(6**k,factorial(k)) for k in range(16))>F(36*100,14)
from sympy import factorint
def v2(x):
    return (x & -x).bit_length()-1
cases=0
for v in primerange(5,100):
    W=1<<(int(v).bit_length()-1)
    for j in (2,3,4):
        k=1<<j
        u=(v**k+1)//2
        f=factorint(u)
        assert v2(u-1)==j+v2(v-1)+v2(v+1)-2
        y=min(t for t in f if v2(t-1)<=v2(u-1))
        assert j+1<=v2(y-1)
        B=len(f)
        if k<4*B:continue
        d=1<<((4*B-1).bit_length())
        assert k%d==0
        z=min(t for t,a in f.items() if t**(a*2*B)>=W**k)
        M=z
        while M**(2*B)<W**k:M*=z
        w=v**(k//d)
        assert w<M and pow(w,d,M)==M-1
        cases+=1
assert cases
print(cases,'large-exponent label and lifting cases passed')
