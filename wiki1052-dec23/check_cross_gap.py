from sympy import primerange, n_order
from itertools import product
from fractions import Fraction as F

def strip(x):
    while x%3==0:
        x//=3
    return x

inc=[0,0,0]
removed=0
for q in primerange(5,50000):
    for p in (2,3):
        d=n_order(p,q)
        if d%2:
            continue
        for t in (1,3,5,9):
            e=int(d//2*t)
            assert pow(p,e,q)==q-1
            if p==2:
                inc[0]+=1
                assert (q+1)%8
            elif e%2:
                inc[1]+=1
                assert q%3==1
            else:
                inc[2]+=1
                assert q%4==1
            if q%3==2:
                assert pow(p,strip(e),q)==q-1
                removed+=int(e!=strip(e))
assert min(inc)>0 and removed>0
print('Binary, odd ternary, even ternary incidences',inc,'nontrivial removals',removed)
for A,B in product(range(101),repeat=2):
    for alpha in (1,F(1,3),F(1,9)):
        odd=max(A-B,0)+max(B-alpha*A,0)
        assert odd>=abs(A-B)
        if alpha<1: assert 3*odd>=A+B
        even=A+max(F(2,3)*B-alpha*A,0)
        assert 5*even>=2*(A+B)
        if alpha<1: assert 3*even>=2*(A+B)
print('Loss comparisons',101**2*3)
