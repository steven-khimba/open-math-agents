"""Finite local controls and direct checks on unitarily summed successors."""
from collections import Counter
from math import prod
from sympy import factorint, primerange, n_order
stats=Counter()
def v3(n):
    assert n
    m=0
    while n%3==0:
        n//=3
        m+=1
    return m
def H(x):
    y=x+1
    return y//(y&-y)//3**v3(y)
for a in range(1,151):
    K=a&-a
    w=K.bit_length()-1
    B=2**K
    f=factorint(2**a+1)
    groups={}
    for q,e in f.items():
        d=int(n_order(B,q))//2
        groups.setdefault(d,[]).append(q)
        for t in (2,3,4,5,7,9):
            if q>=5:assert 16*H(q**t)>=q*q
    agg=prod(H(q**e) for q,e in f.items())
    stats['exponents']+=1
    if w and all((a//K)%q for q in groups[1]):
        assert 9*(w+1)*max(H(q**f[q]) for q in groups[1])>=K
    for p,J in factorint(a//K).items():
        if p==3 and K==1 and J==1:continue
        for j in range(1,J+1):
            d=p**j
            if d==3 and K==1:continue
            F=(B**d+1)//(B**(d//p)+1)
            u=p if (B+1)%p==0 else 1
            assert F%u==0 and set(factorint(F//u))==set(groups[d])
            stats['layers']+=1
            if u>1:stats['removed']+=1
            if j==1 or p%3!=2:
                assert 18*max(H(q**f[q]) for q in groups[d]+([p] if u==p else []))>=d
    if a>3 and len(factorint(a))==1 and a%2:assert 18*agg>=next(iter(factorint(a)))
# Isometry for the two polynomial quotients, computed modulo a large power.
M=3**24
for p in primerange(5,400):
    if p%3!=2:continue
    for K in (1,2,4,8,16,32):
        B=2**K
        vals=[]
        for j in range(1,40):
            x=pow(B,p**(j-1),M)
            g=1
            for _ in range(p-1): g=(1-x*g)%M
            for i,h in enumerate(vals,1):
                assert v3(g-h)==1+v3(p**(j-i)-1)
                stats['spacing']+=1
            vals.append(g)
            if (K==1 or (B+1)%p==0) and v3(p+1)>1:
                assert v3(g+(1 if K==1 else p))==1
                stats['high']+=1
print(dict(stats))
