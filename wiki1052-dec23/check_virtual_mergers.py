"""Finite local controls, including artificial rows. No asymptotic claims."""
from collections import Counter
from fractions import Fraction as F
from sympy import primerange, factorint
from math import prod

def val(n,q):
    assert n>0
    a=0
    while n%q==0:
        a+=1
        n//=q
    return a

c=Counter()
for n in (6,60,90,87360,146361946186458562560000):
    e=factorint(n)
    assert prod(v**j+1 for v,j in e.items())==2*n
    for q in e:
        if q==2:continue
        incoming=[val(v**j+1,q) for v,j in e.items()]
        assert sum(incoming)==e[q]
        if sum(a>0 for a in incoming)>1:
            c['shared bases in examples']+=1
            if (e[q]&-e[q])!=e[q]:c['shortenable in examples']+=1
    c['unitary perfect examples']+=1

for v in primerange(3,180):
    for d in (1,2,3,4,6,8):
        z=v**d
        for q,a in factorint(z+1).items():
            if q==2:continue
            for r in (1,3,5,7,9,15,21,25,27,45):
                real=val(z**r+1,q)
                assert real==a+val(r,q)
                assert q**(real-a)<=r
                assert (z**r+1)%(z+1)==0
                c['lifting checks']+=1
                if real>a:c['strict losses']+=1

# Small local examples only. Neither graph represents a perfect number.
# 5^3+1 pays 3^2 but 5+1 pays 3. 3^2+1 pays 5.
# The rounded two-cycle has both weights one and its product is 4/3.
assert val(5**3+1,3)==2 and val(5+1,3)==1 and val(3**2+1,5)==1
T=F(6,5)*F(10,9)
assert T==F(4,3) and T>1 and T.denominator==3
# 17+1 pays 3^2, so cancelling at a chosen power 3 requires weight two.
assert val(17+1,3)==2
assert F(18,17)*F(4,3)**2==F(32,17)
assert c['strict losses']>0
print(dict(c))
print('shortenable shared exponents in examples:',c['shortenable in examples'])
print('synthetic rounded cycle:',T,'  synthetic weight:',val(18,3))
