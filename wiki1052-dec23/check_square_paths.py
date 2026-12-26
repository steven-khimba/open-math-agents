"""Finite checks for the local identities. No test of the external estimates."""
from collections import Counter
from itertools import product
from math import gcd,isqrt,prod
from random import Random
from sympy import factorint,isprime

stats=Counter()
def v2(n):
    return (n & -n).bit_length()-1
def odd(n):
    return n >> v2(n)
def square(n):
    return n>=0 and isqrt(n)**2==n
for A,B,C,t,h in product(range(1,13),range(2,18),range(1,10),range(1,10),range(10)):
    if not (A*2**t>B>C): continue
    P=A*2**(t+h)-B*2**h+C
    k=min(t,h)
    a,b,X=A*2**(t+h-2*k),B*2**(h-k),2**k
    assert P==a*X*X-b*X+C
    delta=b*b-4*a*C
    assert delta*2**(2*k)==2**h*(B*B*2**h-4*A*C*2**t)
    if not square(P): continue
    p=isqrt(P)
    if delta==0:
        L,c=isqrt(A*2**(t+h)),isqrt(C)
        assert c*c==C and L*L==A*2**(t+h) and p==L-c and L>2*c and 2*L*c==B*2**h
        stats['exact squares']+=1
        continue
    stats['other squares']+=1
    for q in (3,5,7,11,13,17,19,23,29):
        if 2*a*delta%q==0: continue
        for c in range(q):
            if (c*c-C)%q: continue
            z=(p+c)*pow(X,-1,q)%q
            assert (X*(z*z-a)-2*c*z+b)%q==0 and (z*z-a)%q!=0
            stats['conic residues']+=1

for n in [6,60,90,87360,146361946186458562560000]:
    X={int(p):int(p**e) for p,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    O=set(X)-{2}
    reps={q for q in O if X[q]>q}
    roots=reps|{q for q in O if (X[2]+1)%q==0}
    seen=set()
    def descend(p):
        assert p not in seen
        seen.add(p)
        children={q for q in O-roots if (X[p]+1)%q==0}
        assert all(X[q]==q for q in children)
        U=prod(gcd(X[q],X[p]+1) for q in reps)
        assert odd(X[p]+1)==U*prod(children)
        for q in children: descend(q)
    for p in roots: descend(p)
    assert seen==O
    stats['trees cut at repeats']+=len(roots)

def compose(word):
    R,r=1,0
    for m in word: R,r=m*R,m*r+1
    return R,r
# Generate exact affine squares by solving for the bottom odd factor.
alphabet=[2,4,6,8,10,14,18,26]
words=[w for l in range(4) for w in product(alphabet,repeat=l)]
for top in words:
    U,v=compose(top)
    C=U-v
    if not square(C): continue
    c=isqrt(C)
    for mid in words:
        R,r=compose(mid)
        G=R+r+1
        num,den=U*G**2,4*R*C
        if odd(num)%odd(den): continue
        D=odd(num)//odd(den)
        h=max(3,4+v2(den)-v2(num))
        t=h+v2(num)-v2(den)
        F=R*D
        assert U*G**2*2**h==4*F*C*2**t
        z=F*2**t-G+1
        L=isqrt(U*F*2**(t+h))
        P=U*(1+2**h*(z-1))-v
        assert P==(L-c)**2 and D>0 and (U*G**2)%D==0
        assert square(prod(odd(m) for m in top+mid)*D)
        assert (v2(R)+v2(U)+t+h)%2==0
        stats['synthetic exact paths']+=1
        if not isprime(L-c): continue
        assert gcd(L,c)==1
        for q,e in factorint(odd(U*F)).items():
            if e!=2: continue
            if U%q==0:
                assert F%q==0 and G%q and c%q
                stats['copies either side']+=1
            elif R%q==0:
                j=max(j for j,m in enumerate(mid) if m%q==0)
                M,b=compose(mid[j+1:])
                assert (M+b+1)%q==0
                stats['copies below']+=1
# Exact numerical instances of the final collision, before requiring coprimality.
for q,s,d in product([3,5,7,11,13,17,19,23],range(1,8),range(1,35)):
    if s>=q or d%s: continue
    x=d*(q+s)//s
    c=x-d
    assert s*c==d*q and c%q==0
    stats['collisions']+=1

rng=Random(1052)
for _ in range(1000):
    n=rng.randrange(1,28)
    rows=[set(rng.randrange(i) for j in range(rng.randrange(5))) if i else set() for i in range(n)]
    marked={i for i in range(n) if rng.randrange(3)}
    improved={next(iter(rows[i])) for i in marked if len(rows[i])==1} & marked
    d,r,k,keep=[],[],[],[]
    for i,S in enumerate(rows):
        for vec,cost in [(d,1),(r,i in marked and len(S)>=2),(k,i in marked),(keep,i in marked-improved)]:
            vec.append(cost+max((vec[j] for j in S),default=0))
    assert max(keep)<=min(max(k),(max(d)+max(r)+1)//2)
    stats['acyclic graphs']+=1
print(dict(stats))
