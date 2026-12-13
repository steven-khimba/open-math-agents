"""One auxiliary prime to rule out lifts of a signed identity at a deficient odd base."""
from math import isqrt
from itertools import count
def prime(v):
    if v<2:return False
    for b in (2,3,5,7,11,13,17,19,23,29,31,37):
        if v%b==0:return v==b
    d=v-1
    while d%2==0:d//=2
    for b in (2,3,5,7):
        x=pow(b,d,v);h=d
        while x!=1 and x!=v-1 and h<v-1:x=x*x%v;h*=2
        if x!=v-1 and pow(b,d,v)!=1:return False
    return True # prefilter only
def relation(A,B,r,d):
    n=r**d;m=r*n
    # find a generator among the two opposite terms
    for X,Y in [(A,B),(B,A)]:
        u=pow(X,r-1,m);v=pow(Y,r-1,m)
        if pow(u,n//r,m)==1:continue
        z=1
        for j in range(n):
            if z==v:return X,Y,j
            z=z*u%m
    raise ValueError
def find(A,B,r,d):
    # A and B here are the prime bases of the two terms coprime to r.
    N=r**d
    x,y,j=relation(A,B,r,d)
    print('r',r,'x',x,'y',y,'log',j,flush=True)
    for k in count(2,2):
        l=k*N+1
        if k%r==0 or l<=max(A,B) or not prime(l):continue
        u=pow(x,k,l)
        if pow(u,N//r,l)==1 or pow(y,k,l)!=pow(u,j,l):continue
        if not all(l%i for i in range(2,isqrt(l)+1)):continue
        yield k,l,u
def unique(U,V,W,n,l,g):
    assert U+V+W==0 and (U*V*W)%l
    D=set();z=1
    for _ in range(n):D.add(z);z=z*g%l
    assert len(D)==n and z==1
    a=-U*pow(V,-1,l)%l;b=-W*pow(V,-1,l)%l
    return sum((a*x+b)%l in D for x in D)==1
if __name__=='__main__':
    for A,B,r,d,U,V,W in [(2,83,67,1,16,-83,67),(2,89,73,1,16,-89,73),(151,251,331,2,151**3,251**2,-32*331**2)]:
        for k,l,g in find(A,B,r,d):
            if unique(U,V,W,r**d,l,g):
                print(k,l,g,flush=True);break
