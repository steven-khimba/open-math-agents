"""Finite local controls, not proofs of the asymptotic bounds."""
from math import prod
from collections import deque
from sympy import primerange, factorint

def v(m,p):
    assert m
    k=0
    while m%p==0:
        k+=1
        m//=p
    return k

def strip(m):
    return m//(2**v(m,2)*3**v(m,3))

checks=0
for w in range(1,13):
    x=2**(2**w)
    assert v(x+2,3)==1+v(2**w-1,3)
for w in range(7):
    for p in primerange(5,1500):
        m=3**16
        prev=None
        for j in range(1,8):
            # Divide before reducing, retaining one extra digit at w=0.
            y=pow(2,2**w*p**(j-1),3*m)
            g=3 if not w else 1
            F=((pow(y,p,3*m)+1)//g * pow((y+1)//g,-1,m))%m
            if w or p%3==1:
                assert v(F-1,3)==v(p-1,3)+int(w>0)
            else:
                if j==1:
                    assert v(F+1,3)==v(p-2,3)
                if j==2:
                    assert (F-p-3)%9==0
                if prev is not None:
                    assert v(F-prev,3)==1
            prev=F
            checks+=1
print('Prime-power valuation checks:',checks)
cases=0
for a in range(1,151):
    if a%3==0: continue
    w=v(a,2)
    x=2**(2**w)
    for p,J in factorint(a>>w).items():
        if (x+1)%p==0:
            assert v(2**a+1,p)>=J+1
            continue
        prices=[]
        for j in range(1,J+1):
            F=(x**(p**j)+1)//(x**(p**(j-1))+1)
            Q=factorint(F)
            assert all((q-1)%(2**(w+1)*p**j)==0 for q in Q)
            h=max(v(F-1,3),v(F+1,3))
            selected=[q for q in Q if v(q+1,3)<=h]
            assert selected
            prices.append(min(strip(q+1) for q in selected))
            cases+=1
        assert prices[0]*6>=p
        if J>=2 and not(w==0 and J==2 and p%9==5):
            assert prod(prices)*36>=p**J
print('Factored primitive layers:',cases)
for n in (6,60,90,87360,146361946186458562560000):
    D=factorint(n)
    assert prod(p**f+1 for p,f in D.items())==2*n
    start={p:f for p,f in D.items() if p<=3}
    S=sorted({q for p,f in start.items() for q in factorint(p**f+1) if q>3})
    flags={q for q in S if D[q]>1}
    def trace(read):
        known=start.copy()
        scheduled=set(start)|set(S)
        queue=deque(S)
        while queue:
            p=queue.popleft()
            f=read(p) if p not in S or p in flags else 1
            known[p]=f
            for q in sorted(factorint(p**f+1)):
                if q not in scheduled:
                    scheduled.add(q)
                    queue.append(q)
        return known
    messages=[]
    def record(p):
        messages.append(D[p])
        return D[p]
    assert trace(record)==D
    stream=iter(messages)
    assert trace(lambda p:next(stream))==D and next(stream,None) is None
    print('Reconstructed',n,'from',start,'flags',sorted(flags),'extra exponents',messages)
mixed=0
for l in primerange(5,500):
    if l%3!=2: continue
    for p in primerange(5,500):
        if l==p: continue
        mod=3**12
        def P(y): return ((pow(y,l,3*mod)-1)//3*pow((y-1)//3,-1,mod))%mod
        C=P(pow(-2,p,3*mod))*pow(P(-2),-1,mod)%mod
        assert v(C-1,3)==1+v(p-1,3)
        mixed+=1
print('Mixed layer valuation checks:',mixed)
