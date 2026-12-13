"""Independent finite-field check using the signed even term as denominator."""
from itertools import combinations,product
from math import isqrt,prod
from collections import Counter
from functools import lru_cache
from pathlib import Path
L=5040
def prime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
primes=[n for n in range(3,501) if prime(n)]
supports={v for v in combinations(primes,3) if 2*prod(v)>10**7}
assert len(supports)==67362
@lru_cache(None)
def mods(r):
    return [k*r+1 for k in range(L,1,-1) if L%k==0 and prime(k*r+1)]
def reduce_rows(rows,r):
    # Gauss-Jordan reduction of augmented matrix
    M=[list(v) for v in rows];h=0
    for i in range(4):
        k=next((k for k in range(h,len(M)) if M[k][i]%r),None)
        if k is None:continue
        M[h],M[k]=M[k],M[h]
        u=pow(M[h][i],-1,r)
        M[h]=[a*u%r for a in M[h]]
        for k in range(len(M)):
            if k!=h:M[k]=[(x-M[k][i]*y)%r for x,y in zip(M[k],M[h])]
        h+=1
    if any(v[-1]%r for v in M[h:]):return None
    return M[:h]
@lru_cache(maxsize=256)
def logs(r,l):
    for x in range(2,l):
        g=pow(x,(l-1)//r,l)
        if g!=1:break
    # Inverse direction from the original generation.
    D={pow(g,r-j,l):j for j in range(r)}
    assert len(D)==r and D[1]==0
    return D
def options(P,G,S,E,r,l,m):
    D=logs(r,l)
    z=[s*prod(pow(p,e,l) for p,e,j in zip(P,E,G) if j==g)%l for g,s in enumerate(S)]
    out=[]
    rows=[[((g==j)-(g==0))*D[pow(p,m,l)] for p,g in zip(P,G)] for j in [1,2]]
    for x,i in D.items():
        y=(-z[0]-x*z[2])*pow(z[1],-1,l)%l
        if y in D:out.append([rows[0]+[D[y]],rows[1]+[i]])
    return out
def rejects(P,G,S,E,h):
    r=P[h]
    # Build the two unit term ratio as a function of exponent vector modulo r².
    m=r*r
    unit=[i for i in range(3) if i!=G[h]]
    bases=[pow(p,1 if g==unit[0] else -1,m) if g in unit else 1 for p,g in zip(P,G)]
    lhs=[(pow(b,L*(r-1),m)-1)//r for b in bases]
    v=prod(pow(b,e,m) for b,e in zip(bases,E))%m
    rhs=-(pow(v,r-1,m)-1)//r
    H=[lhs+[rhs]]
    many=[]
    for l in mods(r):
        if l in P:continue
        R=options(P,G,S,E,r,l,L)
        if not R:return True
        if len(R)==1:
            H=reduce_rows(H+R[0],r)
            if H is None:return True
        else:many.append(R)
    for R in sorted(many,key=len):
        if len(H)==4:
            if not any(all((sum(v[i]*H[i][-1] for i in range(4))-v[-1])%r==0 for v in pair) for pair in R):return True
        else:break
    else:return False
    def consistent(H,rest):
        if H is None:return False
        return not rest or any(consistent(reduce_rows(H+x,r),rest[1:]) for x in rest[0])
    return not consistent(H,sorted(many,key=len))
def endgame(P,G,S,E):
    r=331
    assert P==[2,151,251,331] and G==[0,1,2,0] and S==[1,-1,-1]
    for m,pr in [(L,[1668241,278041]),(L*r,[276093721,92031241])]:
        H=[]
        for l in pr:
            assert prime(l) and m*r%(l-1)==0
            R=options(P,G,S,E,r,l,m)
            assert len(R)==1
            H+=R[0]
        H=reduce_rows(H,r)
        assert len(H)==4
        E=[e+m*v[-1] for e,v in zip(E,H)]
    v=pow(151,E[1],r**3)*pow(251,-E[2],r**3)%r**3
    assert pow(v,r-1,r**3)!=1
rows=Path('four500.log').read_text().splitlines()
assert len(set(rows))==len(rows)==6932
left=[]
for line in rows:
    a=list(map(int,line.split()))
    P,G,S,E=a[:4],a[4:8],[1]+a[8:10],a[10:]
    assert P[0]==2 and tuple(P[1:]) in supports
    assert all(4<=e<=5043 for e in E)
    for l in [16,27,25,49,11,13,17,19,31,37,41,61,73,181,241,2521,1009,631,421,337,281,211,127,113,71,43,29]:
        assert sum(s*prod(pow(p,e,l) for p,e,u in zip(P,E,G) if u==i) for i,s in enumerate(S))%l==0
    if not any(rejects(P,G,S,E,h) for h in sorted(range(1,4),key=lambda j:E[j]%2520!=1)):
        left.append(line)
        endgame(P,G,S,E)
assert left==Path('four500.left').read_text().splitlines()
print(len(supports),'supports,',len(rows),'distinct checked rows,',len(left),'deeper cases, zero survivors')
