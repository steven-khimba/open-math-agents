"""Synthetic identity tests only, not unitary perfect numbers."""
from fractions import Fraction as F
from random import Random
from math import prod, gcd
rng=Random(105263)
def odd():
    return 2*rng.randint(1,20)+1
prefixes=0
for _ in range(500):
    k=rng.randint(4,10)
    j=rng.randrange(1,k-1)
    r=rng.choice([5,7,11,13,17])
    L=r**rng.randint(0,2)
    y=r
    M=I=1
    G=F(0)
    gs=[]
    for h in range(rng.randint(1,6)):
        i=odd()
        while gcd(i,y)>1:
            i=odd()
        m=2
        while (m*y-1)%i:
            m+=2
        y=(m*y-1)//i
        M*=m
        G+=F(I,M)
        I*=i
        assert I*y==M*(r-G) and G.denominator%2==0
        gs.append(G)
    D=[1]*k
    D[0]=3
    D[j]=r
    U=[odd() for i in D]
    U[j]=L*r
    while (U[j-1]*D[j-1]+1)%r:
        U[j-1]+=2
    U[-1]=2*y*D[0]*odd()-1
    C=[(z*h+1)//w for z,h,w in zip(U,D,D[1:]+D[:1])]
    assert all(c%2==0 and c*w==z*h+1 for c,z,h,w in zip(C,U,D,D[1:]+D[:1]))
    V,P,Q=prod(C),prod(U[:j]),prod(U[j+1:])
    T=V-prod(U)
    Tp=V*M//y-P*Q*L*I
    assert min(T,Tp)>0 and T*Tp%2
    assert Tp*r==I*T+(I*P*Q*L+Tp)*G
    B=sum(prod(C[:i])*prod(U[i+1:j]) for i in range(j))
    S=sum(prod(C[:i])*prod(U[i+1:]) for i in range(j,k))
    K,rem=divmod(T*B+P*S,r)
    assert rem==0 and K%2
    f=F(0)
    for i in list(range(j,k))+list(range(j)):
        f+=F(prod(C[:i]),prod(U[j+1:i+1])) if i>=j else F(T*prod(C[:i]),Q*prod(U[:i+1]))
        for g in gs:
            assert abs(Tp*f-K*I*L*g)>=F(1,f.denominator*g.denominator)
            prefixes+=1
    assert f==F(S,Q)+F(T*B,P*Q)
    assert Tp*f-K*I*L*G==K*(I*T+Tp*G)/(P*Q)
print(500,'synthetic systems and',prefixes,'prefix pairs verified')
