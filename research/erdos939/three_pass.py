from joint import *
from localgraph import admissible,into
from math import prod
t=(20,-77,-3)
raw={-13860:[[-110,440],[-90,720],[210,2520]],92400:[[60,2400],[100,3200],[540,14400]],-355740:[[-539,5929],[-140,6860]]}
def certify(d,GS,l):
    missing={ (0,)*i+(1,)+z for i in range(len(GS)) for z in product(range(l),repeat=len(GS)-1-i)}
    proofs=[]
    for q in qs:
        if not missing:break
        if d%q==0:continue
        L=points(q,d%q)
        if len(L)%l:continue
        H={mul(l,P,q,d) for P in L}
        H|={add(h,(0,0),q,d) for h in H}
        basis=[[mul(j,reduction(P,q),q,d) for j in range(l)] for P in GS]
        rem=set()
        for vec in missing:
            P=None
            for j,n in enumerate(vec):P=add(P,basis[j][n],q,d)
            if P in H:rem.add(vec)
        if rem!=missing:proofs.append(q)
        missing=rem
    return proofs if not missing else None
def prepare(i):
    a,b,c=u=rotations(t)[i]
    d=a*b*c*c
    GS=list(map(into,raw[d]));ts=[None,into([0,0])]
    for x,y in GS:assert y*y==x**3+d*x
    cmd=f'E=ellinit([0,0,0,{d},0]); print([ellrank(E)[2],elltors(E)[1]])\n'
    assert ast.literal_eval(subprocess.check_output(['gp','-fq'],input=cmd,text=True))==[len(GS),2]
    cert={l:certify(d,GS,l) for l in [2,3,5,7,11]}
    print(d,cert,flush=True)
    assert all(cert.values())
    tests=[]
    for p in (2,3,5,7,11):
        idx=next(j for j,x in enumerate(u) if x%p==0)
        k,B=admissible(d,GS,ts,idx,p)
        if B is not None:tests.append((k,B));print(p,k,len(B))
    return d,GS,ts,tests
def projected(q,z):
    d,GS,ts,tests=z
    N=len(points(q,d%q));h=gcd(N,110880)
    while h>50:h//=next(l for l in (2,3,5,7,11) if h%l==0)
    mult=N//h
    tables=[]
    for k,S in tests:
        m=gcd(k,h)
        tables.append((m,{tuple(n%m for n in r[:-1])+(r[-1],) for r in S}))
    basis=[[mul(mult*j,reduction(P,q),q,d) for j in range(h)] for P in GS]
    out={}
    for v in product(range(h),repeat=len(GS)):
        for j in (0,1):
            if not all(tuple(n%m for n in v)+(j,) in S for m,S in tables):continue
            R=mul(mult,reduction(ts[j],q),q,d)
            for i,k in enumerate(v):R=add(R,basis[i][k],q,d)
            out.setdefault(R,set()).add(v+(j,))
    return mult,out,h
if __name__=='__main__':
    data=[prepare(i) for i in range(3)]
    for it in range(3):
        for q in [19,43,23,47,13,17,29,31,37,41,53,59,61,67,71,73,79,83,89,97,107,131,167,223,263]:
            table=[projected(q,z) for z in data]
            sets=[set() for _ in data]
            count=0
            for v in allimages(t,q):
                r=[mul(f,project(rotations(t)[i],rotations(v)[i],q),q,data[i][0]) for i,(f,S,h) in enumerate(table)]
                if all(P in table[i][1] for i,P in enumerate(r)):
                    count+=1
                    for i,P in enumerate(r):sets[i]|=table[i][1][P]
            print(it,q,count,[(len(R),sum(map(len,S.values()))) for R,(f,S,h) in zip(sets,table)],flush=True)
            if not count:exit()
            for R,z,(f,S,h) in zip(sets,data,table):
                if len(R)<sum(map(len,S.values())):z[-1].append((h,R))
