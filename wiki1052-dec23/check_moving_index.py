"""Small residue obstruction to lifting the exceptional base."""
from math import gcd
if not __debug__: raise RuntimeError("Enable assertions")
primes=(13,19,37)
for p in primes:
    assert len({pow(2,j,p) for j in range(p-1)})==p-1
b_values={pow(2,j,36) for j in range(2,8)}
assert {2*b%36 for b in b_values}==b_values
assert all((pow(2,b,13)+1)%13 in (4,10) for b in b_values)
assert all(pow(f,6,13)==1 and pow(f,2,13)!=1 and pow(f,3,13)!=1 for f in (4,10))
states=[(b,z,k) for b in b_values for z in range(36) if gcd(z,36)==1 for k in range(9)]
print("initial",len(states))
for p in primes:
    d=(p-1)&-(p-1)
    assert 9*d%(p-1)==0
    def allowed(b,z,k):
        f=(pow(2,b,p)+1)%p
        l=(pow(2,b*z,p)+1)%p
        assert f*l%p
        return pow(f,d,p)==pow(l*pow(f,-1,p),k*d,p)
    states=[s for s in states if allowed(*s)]
    print(p,len(states))
assert not states
