"""Unique 3-adic lift for the exceptional square in BinaryLogGap."""
try:
    from gmpy2 import mpz
except ImportError:
    mpz=int
# G(l) = ((-2)^(l*l)+(-2)^l-2)/3. Every positive l=2 mod 3
# has v3((-2)^l-1)=1. Lift with the digit derivative -(2l+1).
def G(l,m):
    x=pow(mpz(-2),l,3*m)
    return ((pow(x,l,3*m)+x-2)%(3*m))//3
u=mpz(2)
m=mpz(3)
peak=0
tested=set()
N=1032
for k in range(1,N+1):
    r=G(u,m*3)
    assert r%m==0 and 0<u<m and u%3==2
    if k<=12:
        for i in range(3):
            assert G(u+i*m,m*3)==(r+i*m)%(3*m)
    # A prime l in [3^(j-1),3^j) with v3(F2+1)>=j+5 must
    # occur as the representative at k=j+5.
    if u>=5 and u%2 and u not in tested:
        assert pow(mpz(3),u-1,u*u)!=1
        tested.add(u)
    if u>=5 and u%2 and r:
        assert pow(m,-1,u*u)>=u
    peak=max(peak,int(m//u))
    if m>=3**5*u:
        assert pow(2,u-1,u)!=1
        print('Composite by Fermat at digit',k)
    u+=((-r//m)%3)*m
    m*=3
assert G(u,m)==0
assert u>=3**1024
print('No small inverse at exact valuation for odd representatives >=5 below 3^1024')
print('Distinct odd representatives >=5 failing the base-3 prime-square congruence:',len(tested))
print('Lifted digits',N,'maximum floor(3^k/u_k)',peak)
