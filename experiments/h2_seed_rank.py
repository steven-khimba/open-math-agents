"""Exact subset-sum rank and common-step checks for the seed identity."""
from itertools import product
from math import gcd, prod
from sympy import Matrix, factorint


def check(t, D, groups, c, W):
    m=len(t)
    assert c>=0 and W>0 and sorted(i for _,child in groups for i in child)==list(range(m))
    assert all(U*prod(D[i]*2**t[i]-1 for i in child)>1 for U,child in groups)
    terms=[]
    for v in product((0,1),repeat=m):
        coeff=1
        for U,child in groups:
            assert U>=2
            coeff*=U*prod(D[i] if v[i] else -1 for i in child)-int(not any(v[i] for i in child))
        coeff-=W*((2**c if all(v) else 0)+int(not any(v)))
        if coeff:
            terms.append((sum(x*y for x,y in zip(t,v)),v,coeff))
    assert sum(a*2**s for s,v,a in terms)==0
    if not m:return
    norm=sum(abs(a) for s,v,a in terms)
    h=norm.bit_length()-1
    terms.sort()
    rows=[]
    subtotal=0
    for i,(s,v,a) in enumerate(terms):
        subtotal+=a*2**s
        if i+1==len(terms) or terms[i+1][0]-s>h:
            assert subtotal==0
        else:
            rows.append([x-y for x,y in zip(terms[i+1][1],v)])
    assert Matrix(rows).rank()==m
    for d in range(1,2*max(t)+1):
        err=sum(min(x%d,d-x%d) for x in t)
        assert err+h>=d
    return h


def actual(n):
    f=factorint(n)
    a=f.pop(2)
    s=2**a+1
    S=set(factorint(s))
    T=sorted(set(f)-S)
    X={p:p**e for p,e in f.items()}
    cost={p:((x+1)&-(x+1)).bit_length()-1 for p,x in X.items()}
    qs=[p for p in T if any((X[r]+1)%p==0 for r in S)]
    parents=[next(r for r in S if (X[r]+1)%p==0) for p in qs]
    groups=[]
    for r in S:
        J=[i for i,p in enumerate(parents) if p==r]
        groups.append(((X[r]+1)//prod(qs[i] for i in J),J))
    t=[cost[p] for p in qs]
    D=[(p+1)>>cost[p] for p in qs]
    W=prod(X[r] for r in S)//s
    print(n,t,check(t,D,groups,a-sum(t),W))


def synthetic():
    count=0
    for t in ((2,3),(3,5),(2,3,5),(3,4,7),(2,3,5,7),(2,4,5,6,8)):
        for c in range(8):
            s=2**(sum(t)+c)+1
            q=[2**v-1 for v in t]
            for j in range(len(t)-1):
                first=2*prod(q[:j])-1
                last=prod(q[j:])
                if gcd(s,last)!=1:continue
                U=pow(last,-1,s)
                if U%2:U+=s
                groups=[(U,range(j,len(t)))]
                if j:groups.append((2,range(j)))
                check(t,[1]*len(t),groups,c,first*(U*last-1)//s)
                count+=1
    print('synthetic branching identities',count)


if __name__=='__main__':
    for n in (6,60,90,87360,146361946186458562560000):
        actual(n)
    synthetic()
