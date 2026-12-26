"""Finite tests of the two periods, including cancellation and wrap-around."""
from math import gcd,lcm

def order(g):
    v,x=1,2%g
    while x!=1:
        v,x=v+1,2*x%g
    return v

tests=wrap=equal=nonunit=0
for g in range(101,2000,2):
    v=order(g)
    entries=[]
    for t in range(v):
        for d in range(1,16,2):
            c=pow(2,t,g)*d%g
            if c<=15 and c%2:
                entries.append((t,c,d))
    for t,c,d in entries:
        for u,f,e in entries:
            j=(u-t)%v
            if (max(c,d,f,e)**2 << j)>=g:
                continue
            assert (e*c << j)==d*f
            assert j==0
            tests+=1
            nonunit+=gcd(d,g)>1
            equal+=d!=e
            assert (pow(2,t+v,g)*d-c)%g==0
    if entries:
        t,c,d=entries[-1]
        u,f,e=entries[0]
        j=(u-t)%v
        assert (pow(2,j,g)*e*c-d*f)%g==0
        wrap+=u<t
print('short comparisons',tests,'nonunits',nonunit,'distinct d',equal,'wraps',wrap)
assert min(tests,nonunit,equal,wrap)>0

cases=0
U=1
for h in range(1,301):
    if h%2==0:
        q=h//2
        if q>=3 and q%2 and order(q)==q-1:
            U=lcm(U,q-1)
    for v in range(1,151):
        j=U//gcd(U,v)
        assert j*v==lcm(U,v)
        assert all((v*i%U==0)==(i%j==0) for i in range(1,50))
        cases+=1
print('second period comparisons',cases)
