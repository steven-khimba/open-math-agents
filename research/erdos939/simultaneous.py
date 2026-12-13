"""Small two-prime test of the simultaneous transfer, with d_3=d_5=3."""
from targeted_prime import prime,unique
from math import isqrt
from itertools import count
N=3**3*5**3
def findlog(r,y):
    m=r**4
    x=pow(2,r-1,m)
    assert pow(x,r**2,m)!=1
    return next(i for i in range(r**3) if pow(x,i,m)==pow(y,r-1,m))
a,b=findlog(3,5),findlog(5,3)
for k in count(16,30):
    l=k*N+1
    if not prime(l):continue
    z=pow(2,k,l)
    if any(pow(z,N//p,l)==1 for p in (3,5)):continue
    if pow(5,k*125,l)!=pow(z,125*a,l):continue
    if pow(3,k*27,l)!=pow(z,27*b,l):continue
    assert all(l%i for i in range(2,isqrt(l)+1))
    refs=[(1,2,-3),(1,4,-5),(1,8,-9),(2,3,-5),(1,24,-25)]
    if not all(unique(*row,N,l,z) for row in refs):continue
    print('k',k,'l',l,'generator',z,'logs',a,b)
    for r,p in [(3,5),(5,3)]:
        for i in range(r**3):
            for j in range(r**3):
                assert ((pow(2,i*(r-1),r**4)*pow(p,j*(r-1),r**4))%r**4==1)==((pow(2,i*((l-1)//r**3),l)*pow(p,j*((l-1)//r**3),l))%l==1)
        print(r,'verified',r**6,'pairs')
    break
