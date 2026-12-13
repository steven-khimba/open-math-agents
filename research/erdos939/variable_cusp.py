"""Joint sieve for small diagonal quartics. Pass forced prime divisors explicitly."""
from joint import *
from variablegraph import admissible,into
from excess import primepowers
from math import lcm
import re
def cert(d,G,ts,l):
    missing={ (0,)*i+(1,)+z for i in range(len(G)) for z in product(range(l),repeat=len(G)-1-i)}
    proof=[]
    for q in qs:
        if not missing:break
        if d%q==0:continue
        L=points(q,d%q)
        if len(L)%l:continue
        H={mul(l,P,q,d) for P in L}
        H={add(h,reduction(T,q),q,d) for h in H for T in ts}
        table=[[mul(j,reduction(P,q),q,d) for j in range(l)] for P in G]
        rem=set()
        for v in missing:
            P=None
            for i,n in enumerate(v):P=add(P,table[i][n],q,d)
            if P in H:rem.add(v)
        if len(rem)!=len(missing):proof.append(q)
        missing=rem
    return proof if not missing else None
@lru_cache(None)
def generators(d):
    code=f'E=ellinit([0,0,0,{d},0]);r=ellrank(E);print(r[2],"|",r[4],"|",elltors(E))\n'
    s=subprocess.check_output(['gp','-fq'],input=code,text=True).strip()
    r,L,T=s.split('|')
    G=[tuple(Fraction(x.strip()) for x in z.split(',')) for z in re.findall(r'\[([^\[\]]+)\]',L)]
    order,orders,gens=ast.literal_eval(T)
    if int(r)!=len(G) or not 1<=len(G)<=3 or not all(o==2 for o in orders):return None
    ts=[None]+list(map(into,gens))
    if len(ts)==3:ts.append(plus(ts[1],ts[2],d))
    assert len(ts)==order==len(set(ts))
    for x,y in G+ts[1:]:assert y*y==x**3+d*x
    return G,ts
from variablegraph import plus
def prep(t,i,forced,bound):
    a,b,c=rotations(t)[i]
    d=a*b*c*c
    data=generators(d)
    if data is None:return
    G,ts=data
    proof={l:cert(d,G,ts,l) for l in bound}
    M=1
    for l in bound:
        if proof[l]:M*=l**bound[l]
    if M%2:return
    tests=[]
    for p,j in forced.items():
        if p>13:
            if M%p:continue
            # At a cuspidal prime 4P reduces to O. Test the map on 4G.
            vals=[]
            for g in G:
                g=plus(g,g,d);g=plus(g,g,d)
                z=reduction(g,p)
                if z==(0,0):break
                vals.append(0 if z is None else z[0]*pow(z[1],-1,p)%p)
            if len(vals)==len(G) and any(vals):
                assert a*b*c%p==0
                table={v+(j,) for v in product(range(p),repeat=len(G)) if sum(x*y for x,y in zip(v,vals))%p==0 for j in range(len(ts))}
                tests.append((p,table))
            continue
        try:k,S=admissible(d,G,ts,(j-i)%3,p)
        except ValueError:continue
        if S is None or M%k:continue
        tests.append((k,S))
    print('curve',d,'rank',len(G),'mod',M,'saturation',proof,'tests',[(k,len(S)) for k,S in tests],flush=True)
    return d,G,ts,M,tests
def projected(q,z):
    d,G,ts,M,tests=z
    N=len(points(q,d%q));h=gcd(N,M)
    while h**len(G)>200000:h//=min(l for l,_ in primepowers(h))
    mult=N//h
    tables=[]
    for k,S in tests:
        m=gcd(k,h)
        tables.append((m,{tuple(n%m for n in r[:-1])+(r[-1],) for r in S}))
    basis=[[mul(mult*j,reduction(P,q),q,d) for j in range(h)] for P in G]
    out={}
    for v in product(range(h),repeat=len(G)):
        for j in range(len(ts)):
            if not all(tuple(n%m for n in v)+(j,) in S for m,S in tables):continue
            R=mul(mult,reduction(ts[j],q),q,d)
            for i,k in enumerate(v):R=add(R,basis[i][k],q,d)
            out.setdefault(R,set()).add(v+(j,))
    return mult,out,h
def solve(t,forced=None,limit=150,bound=None):
    if forced is None:forced={2:0,**{p:i for i,u in enumerate(t) for p,e in primepowers(abs(u)) if p!=2}}
    if bound is None:bound={2:5,3:2,5:1,7:1,11:1,13:1}
    data={i:z for i in range(3) if (z:=prep(t,i,forced,bound))}
    if not data:return False
    for it in range(4):
        changed=False
        for q in qs:
            if q>limit:break
            if t[0]*t[1]*t[2]%q==0:continue
            table={i:projected(q,z) for i,z in data.items()}
            keep={i:set() for i in data}
            for v in allimages(t,q):
                r={i:mul(f,project(rotations(t)[i],rotations(v)[i],q),q,data[i][0]) for i,(f,S,h) in table.items()}
                if all(P in table[i][1] for i,P in r.items()):
                    for i,P in r.items():keep[i].update(table[i][1][P])
            if not all(keep.values()):
                print('empty',q,'pass',it);return True
            for i,R in keep.items():
                _,S,h=table[i]
                if len(R)<sum(map(len,S.values())):
                    data[i][-1].append((h,R));changed=True
        if not changed:break
    return False
if __name__=='__main__':
    for t in [(4,-13,9),(1,-13,-3),(2,-31,-1),(1,-1,65),(4,-1,17)]:
        print('result',t,solve(t,{3:2,13:1} if t==(4,-13,9) else None),flush=True)
