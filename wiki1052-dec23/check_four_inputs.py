from fractions import Fraction as F
from collections import Counter

def check(m):
    slots=Counter()
    for i in range(m+1):
        for j in range(1,m-i+3):
            slots[max(0,i+j-2)]+=2**i
    assert all(slots[k]<=4*2**k for k in range(m+1))
    # Solve the exact balance equations for aggregate level visits.
    a=[[F(i==k) for i in range(m+1)]+[F(k==0)] for k in range(m+1)]
    for i in range(m+1):
        for j in range(1,m-i+3):
            a[max(0,i+j-2)][i]-=F(1,2**j)
    for i in range(m+1):
        a[i]=[x/a[i][i] for x in a[i]]
        for k in range(m+1):
            if k!=i:
                a[k]=[x-a[k][i]*y for x,y in zip(a[k],a[i])]
    v=[row[-1] for row in a]
    assert v[0]==2*(m+2) and min(v)>0
    assert sum(x*F(1,2**(m-i+2)) for i,x in enumerate(v))==1
    return v
for m in [*range(21),32,64]:
    v=check(m)
    print(m,v[0],sum(v))
