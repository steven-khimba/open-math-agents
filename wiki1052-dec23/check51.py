"""Exact tests of supplier classification and local deletion arithmetic."""
from fractions import Fraction as F
from math import prod
from collections import Counter
from sympy import divisors, factorint, mobius, n_order, totient, isprime
if not __debug__: raise RuntimeError("Enable assertions")
c=Counter()
def t(x):return ((x+1)&-(x+1)).bit_length()-1
def h(x):return (x+1)>>t(x)
for n in [6,60,90,87360,146361946186458562560000]:
    fs=factorint(n)
    a=fs.pop(2)
    Y=2**a+1
    for p,e in fs.items():
        if Y%p:continue
        X=p**e
        assert t(X)<=2
        if a%2==0:assert t(X)==1
        c["known seed blocks"]+=1
for k in range(1,6):
    from itertools import combinations
    for js in combinations([5,7,13,17,19,31],k):
        Q=prod(2**j-1 for j in js)
        assert Q%3==1
        assert (4*Q-1)%3==0
        assert (12*Q-1)%8==3
        assert (2*Q-1)%8==(1 if k%2==0 else 5)
        c['Mersenne products']+=1
for a in range(4,81,2):
    Y=2**a+1
    seeds=factorint(Y)
    b=a&-a
    groups=[]
    if b==2:
        m=a//2
        for sign in [-1,1]:
            factor=2**m+1+sign*2**((m+1)//2)
            groups.append((factor,m,{p:e for p,e in seeds.items() if factor%p==0}))
            c['signed factors']+=1
    for d in divisors(a//b):
        factor=prod(F(2**(b*i)+1)**int(mobius(d//i)) for i in divisors(d))
        assert factor.denominator==1
        groups.append((int(factor),int(b*totient(d)),{p:e for p,e in seeds.items() if n_order(2,p)==2*b*d}))
    for factor,N,base in groups:
        if not base:continue
        root_product=prod(p**e for p,e in base.items())
        jp=F(root_product,factor)
        J,P=jp.numerator,jp.denominator
        assert a%J==0 and a%P==0
        c['extra binary copies']+=int(J>1)
        c['losses']+=int(P>1)
        for extra in [0,1]:
            roots={p**(e+extra) for p,e in base.items()}
            leaves={int(q) for x in roots if x.bit_length()<=55 for q in factorint(h(x)) if q not in seeds}
            J1=J*prod(base)**extra
            U=prod(map(h,roots))//prod(leaves)*prod(map(h,leaves))
            vertices=roots|leaves
            initial=prod(F(x+1,x) for x in vertices)*F(factor,2**N)
            prefix=1/initial
            for i in range(len(vertices)+1):
                A=prod(F(x+1,x) for x in vertices)
                R=A*F(factor,2**N)
                assert R==F(2)**(sum(map(t,vertices))-N)*P*U/J1
                assert prefix*R==1
                if i:assert R!=1
                if prefix>1:
                    assert 0<prefix-1<=F(2**N,factor)-1
                    c['above one']+=1
                c['deletion stages']+=1
                if not vertices:break
                x=min(vertices)
                assert U%h(x)==0
                U=U//h(x)*x
                prefix*=F(x+1,x)
                vertices.remove(x)
print(dict(c))
# Refined exact-order factors, including both signs, at every split of the odd support.
for d in range(3,141):
    u=d//(d&-d)
    signed=(d%4==2)
    for sign in ([1,-1] if signed else [0]):
        def term(e):
            if not sign:return 2**(d//e)+1
            r=u//e
            return 2**r+1+sign*(1 if r%8 in (1,7) else -1)*2**((r+1)//2)
        inds=[e for e in divisors(u) if mobius(e)]
        factor=prod(F(term(e))**int(mobius(e)) for e in inds)
        assert factor.denominator==1 and (2**d+1)%int(factor)==0
        for w in divisors(u):
            retained=[e for e in inds if w%e==0]
            C=prod((F(term(e))**int(mobius(e)) for e in inds if w%e),start=F(1))
            N=sum((u if signed else d)//e*int(mobius(e)) for e in retained)
            f=factor/(C*F(2)**N)
            g=(u//max(retained)-1)//2 if signed else d//max(retained)
            if g>=4:
                x=F(1,2**g)
                assert abs(1/f-1)<=2*x
                if f<1:assert 1/f<=1+x+x*x/2+8*x**3
                c['normalised products']+=1
print(c['normalised products'],'normalised exact-order product checks')
