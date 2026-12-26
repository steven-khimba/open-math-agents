"""Finite controls for SeedPathMass, no test of asymptotic thresholds."""
from math import gcd,isqrt,prod
from itertools import product,combinations
from fractions import Fraction
from collections import Counter
if not __debug__:raise RuntimeError('Enable assertions')
def v2(n):return (n&-n).bit_length()-1
def factor(n):
    x=2
    while n>1:
        if x*x>n:
            yield n,n
            break
        w=1
        while n%x==0:
            w*=x
            n//=x
        if w>1:yield x,w
        x+=1
def split_word(X,word):
    P=X
    C=1
    for g in word:
        P=(P<<g)-1
        C=(C<<g)+1
    s=sum(word)
    t=v2(X+1);d=(X+1)>>t
    assert P==(d<<(s+t))-C and (1<<s)<=C<(2<<s)
    return P,t,d,C
counts=Counter()
def check(P,p,M,t,d,s,C,a):
    assert P%C==((d<<(s+t))%C)
    assert P%M==0 and (2**a+1)%M==0
    m=next(i for i in range(1,a+1) if pow(2,i,M)==M-1)
    assert a%m==0 and (a//m)%2
    if a%p:
        assert (p-1)%(2*m)==0 and (P-1)%(2*m)==0
    W=s+d.bit_length()+2
    L=max(1,isqrt(m//W))
    j=min(range(1,L+1),key=lambda j:min(j*(s+t)%m,-j*(s+t)%m))
    i=(2*j*(s+t)+m)//(2*m)
    e=j*(s+t)-i*m
    assert abs(e)*L<=m
    v=(C**j<<max(0,-e))-(-1)**i*(d**j<<max(0,e))
    assert v%M==0
    if not v:
        assert s+t<=2 and C==d and e==0
        counts['tiny equality']+=1
    else:
        assert M<=abs(v)
        counts['strict collision']+=1
    counts['split' if P!=M else 'whole']+=1
    return m
for n in (6,60,90,87360,146361946186458562560000):
    D=dict(factor(n));a=v2(n);Y=2**a+1
    seen=set();payments=[]
    for p,P in D.items():
        M=gcd(P,Y)
        if M==1:continue
        X=P;word=[]
        while True:
            assert X not in seen;seen.add(X)
            Q,t,d,C=split_word(X,word)
            assert P==Q
            check(P,p,M,t,d,sum(word),C,a)
            if t>8 or d not in D.values() or d==D[2]:break
            word.insert(0,t);X=d
        payments.append(M)
    assert prod(payments)==Y
    print("n",n,"a",a,"path vertices",len(seen),"payments",payments)
# Sample all prime-power tops to 50,000, including partial payments to
# powers. Compare two tops on a common multiple of their order halves.
rows={}
for P in range(3,50001,2):
    f=list(factor(P))
    if len(f)!=1:continue
    p,_=f[0]
    M=p
    while M<=P:
        a=1;v=2%M
        while v!=1 and v!=M-1 and a<256:
            v=(2*v)%M;a+=1
        if v==M-1:
            X=P;word=[]
            while True:
                Q,t,d,C=split_word(X,word);assert Q==P
                m=check(P,p,M,t,d,sum(word),C,a)
                if a%p==0 or t+sum(word)<=v2(C+1):pass
                else:
                    assert v2(m)<=v2(C+1)
                    rows.setdefault((tuple(word),v2(m)),[]).append((t,d,m,P))
                if t>8 or d<3 or len(word)==4:break
                word.insert(0,t);X=d
        M*=p
for group in rows.values():
    for (t,d,m,P),(u,f,r,Q) in combinations(sorted(group)[:160],2):
        if P==Q:continue
        G=gcd(m,r)>>v2(m)
        delta=(f<<(u-t))-d
        assert delta and delta%G==0 and G<=abs(delta)
        counts['spacing checks']+=1
print(dict(counts))
assert counts['split']>0 and counts['spacing checks']>0
