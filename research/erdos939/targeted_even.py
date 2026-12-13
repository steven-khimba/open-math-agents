"""Two independent characters of the units modulo 16 on odd bases 3,5,7."""
from math import isqrt
examples=[(1,-3,2),(1,-5,4),(1,-9,8)]
for n,k,l in [(2,39,79),(4,553,2213)]:
    assert k%2 and l==n*k+1 and all(l%i for i in range(2,isqrt(l)+1))
    D={pow(t,k,l) for t in range(1,l)}
    assert len(D)==n
    for p in (3,5,7):
        a,b=next((a,b) for a in range(2) for b in range(4) if (-1)**a*5**b%16==p)
        z=1 if n==2 else pow(5,k,l)
        if n==4:assert z*z%l==l-1
        assert pow(p,k,l)==(-1)**a*pow(z,b,l)%l
    for u,v,w in examples:
        assert [(x,y) for x in D for y in D if (u*x+v*y+w)%l==0]==[(1,1)]
        print(n,l,w,pow(u*pow(-v,-1,l),k,l))
assert [j for j in range(1,16,2) if j%4==1 and j in [1,7]]==[1]
