"""Finite local controls for Levels46, HeadCost46, Shared46 and Returns46."""
from sympy import factorint, n_order, primerange, isprime, divisors, totient
from math import gcd, prod
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")
c=Counter()
for n in (6,60,90,87360,146361946186458562560000):
    f=factorint(n)
    a=f[2]
    Y=2**a+1
    seeds=factorint(Y)
    blocks={p**e:p for p,e in f.items() if p!=2}
    odd=lambda t:t//(t&-t)
    J=prod(p**f[p] for p in seeds)//Y
    H=prod(odd(x+1) for x,p in blocks.items() if p not in seeds)
    assert J*H*8**a<=n*4**len(seeds)
    charges=1
    for p in seeds:
        end=p**f[p]
        assert 2*end-1 not in blocks
        x=end
        while (x+1)//2 in blocks: x=(x+1)//2
        if x!=end:
            Z=(end+1)//2
            assert blocks[Z] not in seeds
            if Z%4==3: assert a%4==2
            else: charges*=(Z+1)//2
        elif isprime((x+1)//2) and (x+1)//2!=2:
            r=(x+1)//2
            assert f[r]>=2
            if r in seeds: assert J%r==0
            else: assert odd(r**f[r]+1)>=r-1
            charges*=r-1
        c["seed ends"]+=1
    assert charges<=(J*H)**2
for t in primerange(2,600):
    y=2**(t+1)-3
    if not isprime(y): continue
    e=n_order(2,y)
    assert e%8==4
    c["follower orders"]+=1
for m in range(2,100,2):
    for q in primerange(3,350):
        p=m*q-1
        if not isprime(p): continue
        for D in divisors(p-1):
            g=gcd(m,D)
            assert g<=2
            if D>g: assert q%(D//g)==(2//g)*pow(m//g,-1,D//g)%(D//g)
            c["pair congruences"]+=1
for q in primerange(3,180):
    for k in (1,2,4,8):
        children=[r for r in primerange(3,q) if pow(q,k,r)==r-1 and pow(q,k,r*r)!=r*r-1]
        e=k*prod(children)
        for r in children:
            assert n_order(q,r)==2*k and pow(q,e,r*r)==r*r-1
            c["multiple payments"]+=1
print(dict(c))
