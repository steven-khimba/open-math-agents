"""Check the exact factor split at every subset, and the lift accounting."""
from fractions import Fraction as Q
from math import gcd, prod
from sympy import divisors, factorint, mobius, n_order
if not __debug__: raise RuntimeError("Enable assertions")
splits=lifts=0
for d in range(1,501):
    u=d//(d&-d)
    for sign in ([1,-1] if d%4==2 else [0]):
        def full(l):
            if not sign:return 2**l+1
            j=l//2
            return 2**j+1+sign*(1 if j%8 in (1,7) else -1)*2**((j+1)//2)
        def primitive(l):
            z=prod(Q(full(l//e))**int(mobius(e)) for e in divisors(l//(l&-l)))
            assert z.denominator==1
            return int(z)
        parts={d//e:primitive(d//e) for e in divisors(u)}
        assert prod(parts.values())==full(d)
        for R in divisors(prod(factorint(u))):
            v=prod(p**e for p,e in factorint(u).items() if R%p)
            Z=prod(parts[d//e] for e in divisors(v) if e>1)
            assert parts[d]*Z==prod(Q(full(d//e))**int(mobius(e)) for e in divisors(R))
            assert prod(full(d//p) for p in factorint(v))%Z==0
            if Z>1: assert gcd(Z,pow(2,d,Z)+1)==Z
            splits+=1
for a in range(1,121):
    lifted=1
    for p,e in factorint(2**a+1).items():
        d=int(n_order(2,p))//2
        assert a%d==0 and a//d%2==1
        W=2**d+1
        while W%p==0:
            W//=p
            e-=1
        assert e==factorint(a//d).get(p,0)
        lifted*=p**e
        lifts+=1
    assert a%lifted==0
print(splits,'exact splits and',lifts,'prime lift checks passed')
