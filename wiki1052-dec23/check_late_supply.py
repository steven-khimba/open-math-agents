"""Finite controls for first suppliers, repeated recipients and the two-step prices."""
from fractions import Fraction as Q
from math import gcd,prod
from random import Random
from sympy import factorint

r=Random(1052)
def vp(x,p):
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k
count=early=0
for n in [6,60,90,87360,146361946186458562560000]:
    rows=sorted((p**e,p,e) for p,e in factorint(n).items())
    assert prod(x+1 for x,p,e in rows)==2*n
    ratio=Q(2)
    seen=set()
    for i,(x,p,e) in enumerate(rows):
        I,L=ratio.denominator,ratio.numerator
        A=gcd(x+1,L)
        J=gcd(x,I)
        U=(x+1)//A
        if p!=2:
            assert vp(J,p)==sum(vp(y+1,p) for y,q,d in rows[:i])
        for z,q,d in rows[i+1:]:
            if q==2:continue
            fresh=(U%q==0 and I%q!=0)
            assert fresh==((x+1)%q==0 and all((y+1)%q for y,_,_ in rows[:i]))
            if fresh:
                assert q not in seen
                seen.add(q)
                if p!=2:
                    assert d>vp(x+1,q)
                    early+=1
        ratio*=Q(x,x+1)
        count+=1
    assert ratio==1
print(count,'rows and',early,'odd first payments tested')
def ln_bounds(x):
    z=(x-1)/(x+1)
    assert 0<z<1
    lo=sum(2*z**(2*i+1)/(2*i+1) for i in range(24))
    return lo,lo+2*z**49/(49*(1-z*z))
def log_upper(x):
    return ln_bounds(x)[1]/ln_bounds(Q(2))[0]
for eta,delta in [(Q(1,10**7),Q(1,1000)),(Q(0),Q(1,400))]:
    assert Q(20,11)-log_upper(3+eta)-2*delta>log_upper(Q(15,8))/4
for rho,beta,c in [(105,100,1390),(96,98,509)]:
    result=(Q(10,11)-1+Q(rho,1000))/Q(beta,1000)-Q(1,1000)
    assert result>Q(c,10000)
    print('matching coefficient',result)
for _ in range(20000):
    a=3+Q(r.randint(0,500),1000)
    s=Q(r.randint(0,1000),1000)
    u=Q(r.randint(0,1000),1000)
    v=min(2*u,(a+s)/2)
    assert a+3*s/2+v/2<=a*(1+s/2)*Q(5,4)
    assert a+3*s/2+v/2<=a*(1+s/2)*(1+u/3)
    num=r.randrange(1,100)
    pairs=r.sample(range(num),r.randrange(num+1))
    exceptional=set(r.sample(range(num),r.randrange(num+1)))
    for pen,price in [(145,100),(132,98)]:
        assert pen*(len(pairs)-num)+price*len(exceptional)<=price*len(exceptional.intersection(pairs))
print('20000 exact two-step price and selection controls passed')
