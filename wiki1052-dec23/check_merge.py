"""Exact partial successor forests over small odd prime powers."""
from sympy import factorint, primerange
from math import prod
from fractions import Fraction as F
from collections import Counter
stats=Counter()
def check(p,e,mode):
    # Grow a tree from prime divisors, allowing extra copies at children. Never reuse a prime.
    X={0:p**e}
    parent={}
    I={}
    marks={}
    def explore(v):
        f=factorint(X[v]+1)
        if p in f: marks[v]=f[p]
        for q,k in f.items():
            if q not in (2,p) and q not in X and len(X)<100:
                parent[q]=v
                I[q]=q if mode and q<100 and (len(I)==0 or mode==2 and len(I)<5) else 1
                X[q]=I[q]*q
                explore(q)
    explore(0)
    if len(marks)<3: return
    for reverse in [False,True]:
        for partial in [False,True]:
            h={v:(1 if partial else u) for v,u in marks.items()}
            if sum(h.values())>=e: continue
            order=sorted(h,key=lambda v:(h[v],-v if reverse else v))
            cuts=[]
            for i,v in enumerate(order):
                active=set(order[i:])
                rows=set()
                for w in active:
                    while w:
                        rows.add(w)
                        w=parent[w]
                a={}
                for w in rows|{0}:
                    pay=p**(h[w] if w in active else 0)*prod(q for q in rows if parent[q]==w)
                    a[w],rem=divmod(X[w]+1,pay)
                    assert not rem and a[w]%2==0
                T=prod(I.values())
                L=prod(a.values())*T//prod(I[q] for q in rows)
                b=e-sum(h[w] for w in active)
                D=L-T*p**b
                cuts.append((rows,a,b,D))
            if cuts[0][3]>=T*p**cuts[0][2]: continue
            K=2*(len(cuts[0][0])+1)
            stats['forests']+=1
            stats['partial inputs']+=int(any(I[q]>1 for q in cuts[0][0]))
            stats['tied']+=int(len(set(h.values()))<len(order))
            stats['partial']+=int(h!=marks)
            for i,v in enumerate(order):
                rows,a,b,D=cuts[i]
                G=K*T*T*F(p**b,p**h[v])
                assert 1<=D<=G
                if i==len(order)-1: continue
                other,aa,bb,DD=cuts[i+1]
                assert bb==b+h[v]
                GG=K*T*T*F(p**bb,p**h[order[i+1]])
                if i:
                    z=h[order[i-1]]
                    assert p**z<=8*T**3*G*max(G,GG)
                    assert p**(bb+h[order[i+1]])<=8*T**9*K**3*p**(3*b+cuts[i-1][2])
                    stats['three-site inequalities']+=1
                if v in other:
                    assert DD%p**h[v]==0
                    stats['surviving ancestor']+=1
                    continue
                w=v
                A=1
                R=F(0)
                path=[]
                theta=F(D*p**h[v],T*p**b)
                J=1
                while w and w not in other:
                    assert (theta-R)*T*G*A>=1
                    path.append(w)
                    A*=a[w]
                    R+=F(J,A)
                    J*=I[w]
                    w=parent[w]
                assert set(path)==rows-other
                assert theta-R==F(DD+D*R,T*p**b)>0
                assert (theta-R)*T*G*A>=1
                assert max([a[q] for q in path]+[prod(a.values())//A])<=8*T**2*G*max(G,GG)
                stats['paths']+=1
                stats['partial paths']+=int(J>1)
                stats['multiple steps']+=int(len(path)>1)
                stats['folded at parent']+=int(bool(w))
                stats['folded at origin']+=int(not w)
for p in primerange(3,18):
    for e in range(4,51):
        if (p**e).bit_length()<=70:
            for mode in range(3): check(p,e,mode)
print(dict(stats))
assert stats['partial paths'] and stats['three-site inequalities']
# Entropy of rational upper envelope, verified with integer powers.
# Compare via a rational series for ln x after range reduction.
def lowlog(x):
    k=0
    while x>=2: x/=2; k+=1
    z=(x-1)/(x+1)
    return k+sum(2*z**(2*i+1)/(2*i+1) for i in range(10))/F(693148,1000000)
v=[F(1,2)+F(1,65536),F(1,4),F(3,28)]+[F(1,7*2**j) for j in range(1,12)]
v.append(1-sum(v))
assert 0<v[-1]<=v[-2]
bound=sum(w*lowlog(1/w) for w in v)
print('entropy lower bound',float(bound))
assert bound>F(203,100)
