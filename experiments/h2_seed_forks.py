"""Exact tests for the two seed congruences and the one-child bound."""
from math import gcd, prod
from itertools import product
from sympy import factorint


def local(a,t,U,D,P,w):
    assert P*w == U*(D*2**t-1)-1
    assert P*w>=2**t and (2**a+1)%P==0
    k,r=divmod(a,t)
    A,B=U*D,U+1
    left=2**r*B**k+A**k
    right=B**(k+1)+2**(t-r)*A**(k+1)
    assert left%P==right%P==0
    assert 2**t<=P*w<=w*min(left,right)
    assert 2**(t*t) <= (2*w)**(2*t)*max(A,B)**(2*(a+t))
    return r*2<=t


def check(n):
    f=factorint(n)
    a=f.pop(2)
    s=2**a+1
    seed=factorint(s)
    S=set(seed)
    T=sorted(set(f)-S)
    X={p:p**e for p,e in f.items()}
    t={p:((x+1)&-(x+1)).bit_length()-1 for p,x in X.items()}
    d={p:(x+1)>>t[p] for p,x in X.items()}
    D={p:(p+1)>>t[p] for p in T}
    W=n//(2**a*s*prod(T))
    assert prod(d[p] for p in T)<=W*prod(D.values())
    cost=sum(t[p] for p in S)
    budget=2**(1+len(T))*W*prod(D.values())
    assert 2**cost<=budget**2
    for parents in product(*([r for r in f if d[r]%p==0] for p in T)):
        assigned={r:[] for r in f}
        for p,r in zip(T,parents):
            assigned[r].append(p)
        single=0
        all_leaders=0
        side=1
        for r in S:
            if not assigned[r]:continue
            q=max(assigned[r],key=t.get)
            side*=prod(assigned[r])//q
            U=(X[r]+1)//q
            P=r**seed[r]
            local(a,t[q],U,D[q],P,X[r]//P)
            all_leaders+=t[q]
            if len(assigned[r])==1:single+=t[q]
        assert 2**a<=2**all_leaders*budget**3*side
        assert 2**a<=2**(single+sum(t[q] for r in S if len(assigned[r])>=2
                                 for q in assigned[r]))*budget**3
        print(n,a,single,all_leaders,side)


if __name__=='__main__':
    for n in (6,60,90,87360,146361946186458562560000):
        check(n)
    sides=[0,0]
    for t in range(2,10):
        for U in range(2,22,2):
            for D in (1,3,5,7):
                x=U*(D*2**t-1)-1
                for a in range(t,61):
                    P=gcd(x,2**a+1)
                    if P>1:
                        sides[local(a,t,U,D,P,x//P)]+=1
    print('synthetic congruence controls',sides)
    assert min(sides)>0
