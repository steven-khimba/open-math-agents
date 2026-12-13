"""Finite coset sieve for the 23 residual quartics. No input from previous sieve verdicts."""
descent_cases={(4,-125,121),(4,-5,14641),(58564,-5,1),(4,-125,1771561)}
import pair17 as two
from pair17 import certify, bad2, tabulate, into, plus
from full import *
from extra_bad import constraints
from joint import project,allimages
from math import lcm
def rank_one(t,i,data,M=27720):
    a,b,c=u=rotations(t)[i]
    d=a*b*c*c
    if d not in data:return
    G,orders,gens=data[d]
    assert len(orders)==len(gens) and all(o==2 for o in orders)
    assert all(y==0 and x**3+d*x==0 for x,y in gens)
    ts=[None]
    for H in gens:ts.extend([plus(P,into(H),d) for P in ts])
    assert len(set(ts))==2**len(gens)
    cert={}
    for q in qs:
        if d%q==0:continue
        L=points(q,d%q)
        g=reduction(G,q)
        for l in (2,3,5,7,11):
            if l in cert or len(L)%l:continue
            R={mul(l,P,q,d) for P in L}
            if all(add(g,reduction(T,q),q,d) not in R for T in ts):cert[l]=q
        if len(cert)==5:break
    if len(cert)!=5:return
    k,S=constraints(u,data,None if t in descent_cases else (-i)%3)
    M=lcm(M,k)
    assert M%k==0
    out=set()
    for n,T in S:
        j=sum(b<<e for e,b in enumerate(T))
        for x in range(n,M,k):out.add((x,0,j))
    print('rank1',i,d,G,cert,'bad period',k,'cosets',len(out),flush=True)
    return d,[G,None],ts,M,out

def rank_two_check():
    for d,(G,T) in two.raw.items():
        cmd=f'E=ellinit([0,0,0,{d},0]); print([ellrank(E)[2],elltors(E)[1]])\n'
        r,o=ast.literal_eval(subprocess.check_output(['gp','-fq'],input=cmd,text=True))
        assert r==2 and o==2**len(T)
        assert len(set(map(tuple,T)))==len(T) and all(y==0 and x**3+d*x==0 for x,y in T)
def solve(t,db):
    if t in getattr(two,"cases",set()):
        two.t=t
        rank_two_check()
        data={}
        for i in range(3):
            z=two.prepare(i) or rank_one(t,i,db)
            if z:data[i]=z
    else:
        data={i:z for i in range(3) if (z:=rank_one(t,i,db))}
    if not data:return False
    for i,(d,gs,ts,M,S) in data.items():
        assert M%2==0 and 1884960%M==0 and len(set(ts))==len(ts)
        assert all(0<=j<len(ts) and 0<=x<M and 0<=y<M for x,y,j in S)
    if any(not z[-1] for z in data.values()):return True
    for q in qs + qs + qs[:35]:
        if q<13 or q==17:continue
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
    rows=[ast.literal_eval(l) for l in Path('extra11.log').read_text().splitlines() if l.startswith('(')]
    data=getdata({a*b*c*c for t in rows for a,b,c in rotations(t)})
    for t in rows:print('result',t,solve(t,data),flush=True)
