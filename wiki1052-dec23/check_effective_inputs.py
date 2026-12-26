"""Directed rational bounds on the geometric tail and all cap intervals."""
from fractions import Fraction as F
if not __debug__: raise RuntimeError("Enable assertions")
def root_bounds(v):
    assert 0<=v<=2
    a,b=0,2*10**12
    while b-a>1:
        m=(a+b)//2
        if F(m,10**12)**10<=v:a=m
        else:b=m
    return F(a,10**12),F(b,10**12)
def up(v):return v*root_bounds(v)[1]
q=1/(2*root_bounds(F(2))[0]-1)
# x>=1/3, cap c=1-2x. Breaks at (1-x)/c = n.
values=[]
for n in range(2,101):
    c=F(1,2*n-1)
    x=(n-1)*c
    values.append((up(x)+(n-2)*up(c)+q*up(2*c),n))
# n>=100: cap at most 1/199, remainder <= 100/199.
values.append((up(F(1,2))+F(100,199)*root_bounds(F(1,199))[1],101))
best,n=max(values)
assert best<F(8585,10000) and q<F(8745,10000)
assert F(8586,10000)**10*F(459,100)<1
assert F(875,1000)**10*F(379,100)<1
print('max upper',float(best),'at',n,'geometric upper',float(q))
print('thresholds',4.59,3.79)
def check(parts):
    assert sum(parts)==1
    m=sum(up(x) for x in parts)
    l=sum(x*root_bounds(x)[0] for x in parts)
    print(float(1/m**10),float(1/l**10))
    return l**10*F(459,100)>1
assert check([F(2,5)]+[F(3,20)]*4)
assert not check([F(1,5)]*5)
assert check([F(4,5)]+[F(1,500)]*100)
