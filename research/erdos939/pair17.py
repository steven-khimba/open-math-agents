from joint import *
from full_bad import plus,into
from math import lcm
t=(14,-225,1)
raw={-3150:([[-45,225],[630,15750]],[[0,0]]),-44100:([[-150,1800],[-90,1800]],[[-210,0],[0,0]]),708750:([[450,20250],[4050,263250]],[[0,0]])}
def certify(d,GS,ts,l):
    missing={(1,r) for r in range(l)}|{(0,1)}
    proofs=[]
    for q in qs:
        if not missing:break
        if d%q==0:continue
        L=points(q,d%q)
        if len(L)%l:continue
        H={mul(l,P,q,d) for P in L}
        G,F=[reduction(P,q) for P in GS]
        H={add(h,reduction(T,q),q,d) for h in H for T in ts}
        rem={(i,j) for i,j in missing if add(mul(i,G,q,d),mul(j,F,q,d),q,d) in H}
        if rem!=missing:proofs.append(q)
        missing=rem
    return proofs if not missing else None
def bad2(d,GS,ts,idx,p):
    def atzero(P):return P is None or P[0].denominator%p==0
    tables=[]
    for G in GS:
        L=[None]
        for j in range(64):
            P=plus(L[-1],G,d)
            if atzero(P):break
            L.append(P)
        else: return 1,None
        tables.append(L)
    u,v=tables
    k=lcm(len(u),len(v))
    good=set()
    for ti,T in enumerate(ts):
        for i in range(k):
            P=plus(T,u[i%len(u)],d)
            for j in range(k):
                Q=plus(P,v[j%len(v)],d)
                if idx==0:ok=atzero(plus(Q,into((0,0)),d))
                elif idx==1:ok=atzero(Q)
                else:ok=not atzero(Q) and not atzero(plus(Q,into((0,0)),d)) and atzero(plus(Q,Q,d))
                if ok:good.add((i,j,ti))
    return k,good
def prepare(i):
    a,b,c=u=rotations(t)[i]
    d=a*b*c*c
    if d not in raw:return None
    GS,T=raw[d]
    GS=list(map(into,GS));ts=[None]+list(map(into,T))
    if len(ts)==3:ts.append(plus(ts[1],ts[2],d))
    for x,y in GS+ts[1:]:assert y*y==x**3+d*x
    cert={l:certify(d,GS,ts,l) for l in [2,3,5,7,11,17]}
    print(d,cert,flush=True)
    if not all(cert.values()):return None
    m=1;S={(0,0,j) for j in range(len(ts))}
    for p in (2,3,5,7,11,17):
        if not S:break
        if d%p and p!=2:continue
        idx=(-i)%3 if p==2 else next(j for j,x in enumerate(u) if x%p==0)
        from local17 import admissible
        k,B=admissible(d,GS,ts,idx,p)
        if B is None or 1884960%k:continue
        M=lcm(m,k)
        S={(x,y,T) for r,s,T in S for x in range(r,M,m) for y in range(s,M,m) if (x%k,y%k,T) in B}
        m=M
        print(p,k,len(B),m,len(S),flush=True)
    if t==(8,-121,-7):
        M=lcm(m,4*3*7*11)
        S={(x,y,T) for r,s,T in S for x in range(r,M,m) for y in range(s,M,m)}
        m=M
    return d,GS,ts,m,S
def tabulate(q,data):
    d,GS,ts,m,S=data
    N=len(points(q,d%q))
    h=N//gcd(N,m)
    X,Y=[mul(h,reduction(P,q),q,d) for P in GS]
    TQ=[mul(h,reduction(P,q),q,d) for P in ts]
    def make(P):
        L=[None]
        for j in range(1,N//h):L.append(add(L[-1],P,q,d))
        return L
    U,V=make(X),make(Y)
    return h,{(x,y,j):add(add(U[x%len(U)],V[y%len(V)],q,d),TQ[j],q,d) for x,y,j in S}
if __name__=='__main__':
    data={i:z for i in range(3) if (z:=prepare(i))}
    tabs={}
    for q in qs:
        if q<11:continue
        tabs[q]={i:tabulate(q,z) for i,z in data.items()}
    for it in range(10):
        changed=False
        for q,tab in tabs.items():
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
                if not S:print('empty',q,i);exit()
                if len(S)!=old:print('reduce',q,i,old,len(S));changed=True
        if not changed:break
