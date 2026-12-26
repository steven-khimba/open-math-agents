from itertools import combinations_with_replacement, accumulate
from fractions import Fraction as F
from math import isqrt
y=[16,8,4,2,1,1,0,0]
Y=list(accumulate(y))
count=0
for raw in combinations_with_replacement(range(13),8):
    x=raw[::-1]
    d=0
    z=[]
    for a,b,v in zip(accumulate(x),Y,x):
        new=max(d,a-b)
        z.append(v-new+d)
        d=new
    assert min(z)>=0 and z==sorted(z,reverse=True)
    assert all(a<=b for a,b in zip(accumulate(z),Y))
    assert sum(x)-sum(z)==max([0]+[a-b for a,b in zip(accumulate(x),Y)])
    count+=1
# upper bound using sqrt(2)>1.414
q=sum(F(1,2**(3*i//2))*(F(1000,1414) if i%2 else 1) for i in [1,2,3,4,5,5])
assert 3*q*q<1
assert 2/(2*F(1415,1000)-1)>1
print(count,'prefix checks passed; q <=',float(q),'three contracts, four fails even for infinite geometric sum')
