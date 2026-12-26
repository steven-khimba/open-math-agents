"""Finite models for MovingPrefix. These are not unitary perfect numbers."""
from itertools import product
from math import prod

def val(x):
    assert x
    return (x & -x).bit_length()-1

indices=[2,3,5,7,13,17,19,31,61,89,107,127,521,607,1279]
cases=cuts=near=0
for h in range(1,6):
    for c in product([-6,-4,2,12],repeat=h):
        C=-5 if c[0]<0 else 3
        def values(stop):
            return [x*prod(1-2**t for t in indices[j:stop:h]) for j,x in enumerate(c)]
        V=C*prod(z-1 for z in values(len(indices)))
        # A finite analogue of the real limiting product.
        A=2**sum(indices)+1
        B=prod(2**i-1 for i in indices)
        for m in range(2,len(indices)):
            k=indices[m]
            S=sum(indices[:m])
            Q=prod(2**t-1 for t in indices[:m])
            d=A*Q-B*2**S
            assert d>0 and d*2**k<=2*A*2**S
            assert indices[m-1]<=d.bit_count()+B.bit_count()
            z=values(m)
            F=C*prod(x-1 for x in z)-V
            assert val(F)==k+val(c[m%h])
            cases+=1
            near+=int(m+1<len(indices) and indices[m+1]==k+2 and val(c[m%h])==2)
            L=prod(c)*(-1)**m
            assert prod(z)==L*Q
            if S<=k+2:
                continue
            order=sorted(range(h),key=lambda j:sum(indices[j:m:h]))
            for j in range(h):
                u,w=order[:j],order[j:]
                Zu,Zw=[prod(z[i] for i in g) for g in (u,w)]
                Pu,Pw=[prod(z[i]-1 for i in g) for g in (u,w)]
                R=A*Zu*F-C*Pu*L*B*2**S
                assert R==A*C*Zu*Pu*(Pw-Zw)-A*V*Zu+C*Pu*L*d
                assert val(R)==val(Zu)+val(F)
                cuts+=1
print(cases,'valuation checks,',near,'gap-two cases with cost two,',cuts,'nonzero eliminations')
