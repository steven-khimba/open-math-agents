from mw import *
def plus(P,Q,d):
    if not P:return Q
    if not Q:return P
    x,y=P;u,v=Q
    if x==u and y==-v:return None
    s=(3*x*x+d)/(2*y) if x==u else (y-v)/(x-u)
    t=s*s-x-u
    return (t,s*(x-t)-y)
def into(P):return tuple(map(Fraction,P))
def times(n,P,d):
    R=None
    for _ in range(n):R=plus(R,P,d)
    return R
@lru_cache(None)
def coset(d,G,orders,gens,idx,p):
    def atzero(P):return P is None or P[0].denominator%p==0
    G=times(p,G,d) if p!=2 else G
    if p!=2:gens=tuple(times(p,H,d) for H in gens)
    # E1 at 2 is the subgroup of points reducing to the identity.
    pts=[None]
    for i in range(1,65):
        P=plus(pts[-1],G,d)
        if atzero(P):break
        pts.append(P)
    else:return 1,None
    k=len(pts)
    if k&(k-1):return 1,None
    good=set()
    for T in product(*(range(n) for n in orders)):
        s=None
        for n,H in zip(T,gens):
            for _ in range(n):s=plus(s,H,d)
        for n,Q in enumerate(pts):
            P=plus(Q,s,d)
            I=atzero(P);J=atzero(plus(P,into([0,0]),d))
            if [J,I,not I and not J and atzero(plus(P,P,d))][idx]:
                good.add((n,T))
    return k,good
def constraints(t,data,idx):
    a,b,c=t;d=a*b*c*c
    G,orders,gens=data[d]
    m=1
    R={(0,T) for T in product(*(range(n) for n in orders))}
    for p in (2,3,5,7):
        if p>2 and d%p:continue
        pos=idx if p==2 else next(i for i,v in enumerate(t) if v%p==0)
        k,S=coset(d,G,tuple(orders),tuple(map(into,gens)),pos,p)
        if S is None:continue
        N=max(m,k)
        R={(j,T) for n,T in R for j in range(n,N,m) if (j%k,T) in S}
        m=N
    return m,R
