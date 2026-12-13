"""Small coefficient cases via a variable-prime rank-one coset sieve."""
from extra import *
from excess import primepowers
from localgraph import graph
from math import lcm
def rank1(t,i,db):
    a,b,c=u=rotations(t)[i];d=a*b*c*c
    if d not in db:return
    G,orders,gens=db[d]
    if not all(o==2 for o in orders):return
    ts=[None]
    for H in gens:ts.extend(plus(P,into(H),d) for P in list(ts))
    assert len(set(ts))==len(ts)
    M=1;S={(0,j) for j in range(len(ts))}
    for p in sorted({2}|{p for p,_ in primepowers(abs(a*b*c))}):
        idx=(-i)%3 if p==2 else next(j for j,v in enumerate(u) if v%p==0)
        if p>11:
            # At a cuspidal prime the nonsingular reduction is additive of order p.
            # 2P is in the formal group, torsion here has exponent 2.
            H=G
            for _ in range(3):
                H=plus(H,H,d)
                Q=reduction(H,p)
                if Q is not None and Q!=(0,0):
                    m=lcm(M,p)
                    S={(x,j) for n,j in S for x in range(n,m,M) if x%p==0}
                    M=m
                    break
            continue
        trans,O,ok=graph(d,tuple([G]+ts[1:]),p)
        k=O[0];m=lcm(M,k)
        choices=set()
        for j in range(len(ts)):
            r=trans[0][j] if j else 0
            for n in range(k):
                if ok[r][idx]:choices.add((n,j))
                r=trans[r][0]
        S={(x,j) for n,j in S for x in range(n,m,M) if (x%k,j) in choices}
        M=m
    m=lcm(M,120)
    cert={}
    for q in qs:
        if d%q==0:continue
        L=points(q,d%q)
        g=reduction(G,q)
        for l,_ in primepowers(m):
            if l in cert or len(L)%l:continue
            R={mul(l,P,q,d) for P in L}
            if all(add(g,reduction(T,q),q,d) not in R for T in ts):cert[l]=q
    if any(l not in cert for l,_ in primepowers(m)):return
    V={(x,0,j) for n,j in S for x in range(n,m,M)}
    print('rank one',d,cert,'M',m,'cosets',len(V))
    return d,[G,None],ts,m,V
def check(t,db):
    data={i:z for i in range(3) if (z:=rank1(t,i,db))}
    if not data:return False
    if any(not z[-1] for z in data.values()):return True
    for q in qs+qs:
        if t[0]*t[1]*t[2]%q==0:continue
        tab={i:tabulate(q,z) for i,z in data.items()}
        ims={i:{D[s] for s in data[i][4]} for i,(h,D) in tab.items()}
        keep={i:set() for i in tab}
        for xyz in allimages(t,q):
            r={}
            for i,(h,D) in tab.items():
                r[i]=mul(h,project(rotations(t)[i],rotations(xyz)[i],q),q,data[i][0])
                if r[i] not in ims[i]:break
            else:
                for i,P in r.items():keep[i].add(P)
        for i,(h,D) in tab.items():
            S=data[i][4]
            old=len(S)
            S.intersection_update({s for s in S if D[s] in keep[i]})
            if len(S)!=old:print('step',q,i,old,len(S))
            if not S:return True
    return False
if __name__=='__main__':
    rows=[(1,-31,-1),(1,-47,-1),(1,-19,3),(2,-31,-1)]
    db=getdata({a*b*c*c for t in rows for a,b,c in rotations(t)})
    for t in rows:print(t,check(t,db))
