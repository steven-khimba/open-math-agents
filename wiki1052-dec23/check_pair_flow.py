from math import gcd, comb, log
from sympy import primerange, isprime, n_order
from collections import defaultdict

def val(n,q):
    f=0
    while n%q==0:
        n//=q
        f+=1
    return f

groups=edges=lifts=0
for r in primerange(3,5000):
    p=2*r-1
    if not isprime(p): continue
    order=int(n_order(2,p))
    if order%2:continue
    D=order//2
    assert (r-1)%D==0
    for a in (1,3,5,9,15):
        e=D*a
        assert pow(r,e,p)==p-1
        prods=defaultdict(lambda:1)
        lift=1
        for s in primerange(3,2000):
            if pow(r,e,s)!=s-1:continue
            d=int(n_order(r,s))//2
            g=D//gcd(D,d)
            assert e%(d*g)==0 and (e//(d*g))%2==1
            assert gcd(r-1,s-1)%(D//g)==0
            k=val(r**d+1,s)
            f=k+val(e//d,s)
            assert pow(r,e,s**f)==s**f-1 and pow(r,e,s**(f+1))!=s**(f+1)-1
            assert pow(r,s-1,s**k)==1
            lift*=s**(f-k)
            prods[g]*=s**k
            lifts+=int(f>k)
            edges+=1
        assert e%lift==0
        for g,v in prods.items():
            assert pow(r,e//g,v)==v-1
            groups+=1
print('orders',edges,'lifted edges',lifts,'groups',groups)
roots=0
for X in [8,16,32,64,128,256,512,1024]:
    for s in primerange(3,2*X):
        for k in (2,3,4):
            j=0
            while (2*X)**(j+1)<s**k:j+=1
            m=sum(pow(r,s-1,s**k)==1 for r in primerange(X,2*X))
            assert comb(m+j,m)<=s-1
            roots+=int(m*j>0)
print('nonempty root tests',roots)
assert 1-.77+.77*log(.77)>.028 and 1.5*log(2)>1.039
