from collections import Counter
from fractions import Fraction
from math import prod,log2,isclose
from sympy import divisors,factorint,mobius,n_order,totient
stats=Counter()
def v(x,p):
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k
def check(p,e):
    b=e&-e
    u=e//b
    ds=list(map(int,divisors(u)))
    Y=p**e+1
    layers={d:1 for d in ds}
    layers[1]=2**v(Y,2)
    losses={d:1 for d in ds}
    lift=1
    for q,f in factorint(Y).items():
        q,f=int(q),int(f)
        if q==2: continue
        d=int(n_order(p,q))//(2*b)
        assert d in ds
        l=v(u//d,q)
        X=q**(f-l)
        assert X>1 and (p**(b*d)+1)%X==0 and (X-1)%(2*b*d)==0
        layers[d]*=X
        lift*=q**l
        for j in range(1,l+1):
            losses[d*q**j]*=q
        stats['odd payments']+=1
        stats['lifted']+=l>0
        stats['multiple extra copies']+=l>1
    assert u%lift==0 and lift==prod(losses.values()) and prod(layers.values())*lift==Y
    for d in ds:
        F=prod(Fraction(p**(b*t)+1)**int(mobius(d//t)) for t in divisors(d))
        assert F==layers[d]*losses[d]
        assert abs(log2(int(F))-b*int(totient(d))*log2(p))<2
        stats['layers']+=1
    for k in (1,2,3,7):
        r=1/(k+1)
        for t in (1,.5):
            direct=sum((int(totient(d))/d)**t*(d/u)**r for d in ds)
            fac=prod(q**(-f*r)+(1-1/q)**t*sum(q**(-r*j) for j in range(f)) for q,f in factorint(u).items())
            assert isclose(direct,fac,rel_tol=1e-12)
            stats['products']+=1
for p in (2,3,5,7,11,13,17,19,23,29,31):
    for e in range(1,1+int(70/log2(p))):check(p,e)
for p,e in [(2,81),(2,105),(2,135),(3,50),(5,81)]:check(p,e)
print(dict(stats))
for m in (3,7,15,30,60,120):
    from sympy import primerange
    ps=list(primerange(3,2000))[:m]
    print(m,'odd primes, multipliers',*[round(prod(1+q**(-1/(k+1))-1/q for q in ps),3) for k in (1,2)])
