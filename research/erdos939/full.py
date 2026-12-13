"""One elliptic quotient at a time. Sieve cosets of 2-power index at good primes."""
from fractions import Fraction
from itertools import product
from functools import lru_cache
import ast,subprocess
from math import gcd,isqrt
from pathlib import Path
qs=[q for q in range(3,800) if all(q%i for i in range(2,isqrt(q)+1))]
def add(P,Q,p,d):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u:
        if (y+v)%p==0:return None
        a=(3*x*x+d)*pow(2*y,-1,p)%p
    else:a=(y-v)*pow(x-u,-1,p)%p
    s=(a*a-x-u)%p
    return (s,(a*(x-s)-y)%p)
def mul(n,P,p,d):
    R=None
    while n:
        if n&1:R=add(R,P,p,d)
        P=add(P,P,p,d);n//=2
    return R
@lru_cache(None)
def roots(p,k):
    r=[[] for _ in range(p)]
    for i in range(p):r[pow(i,k,p)].append(i)
    return r
@lru_cache(None)
def points(p,d):
    return [None]+[(x,y) for x in range(p) for y in roots(p,2)[(x**3+d*x)%p]]
def reduction(P,p):
    if not P or P[0].denominator%p==0:return None
    return tuple(int(k.numerator*pow(k.denominator,-1,p)%p) for k in P)
def image(a,b,c,p):
    r=roots(p,4)
    if r[-a*pow(c,-1,p)%p]:yield None
    for x in range(p):
        for z in r[(-a*x**4-b)*pow(c,-1,p)%p]:
            yield (-a*c*x*x%p,-a*c*c*x*z*z%p)
def getdata(ds):
    code='default(parisizemax,256000000);\n'
    for d in sorted(ds):
        code+=f'E=ellinit([0,0,0,{d},0]);r=ellrank(E);print({d},"|",r[2],"|",r[4],"|",elltors(E))\n'
    proc=subprocess.run(['gp','-fq'],input=code,capture_output=True,text=True,check=True)
    data={}
    for l in proc.stdout.splitlines():
        D,r,L,T=l.split('|')
        if r!='1' or L=='[]':continue
        P=tuple(Fraction(x.strip()) for x in L.split(']')[0][2:].split(','))
        d=int(D)
        assert P[1]**2==P[0]**3+d*P[0]
        order,orders,gens=ast.literal_eval(T)
        data[d]=P,orders,gens
    return data
def test(t,data,idx):
    a,b,c=t;d=a*b*c*c
    if d not in data:return None
    G,orders,gens=data[d]
    cosets=list(product(*(range(n) for n in orders)))
    from full_bad import constraints
    mod,allowed=constraints(t,data,idx)
    if allowed is None: return None
    proof={};steps=[]
    for p in qs:
        if d%p==0:continue
        pts=points(p,d%p);N=len(pts);k=gcd(N,32*3*5*7)
        if k<=1:continue
        odd=N//k;g=reduction(G,p)
        ts={}
        for T in cosets:
            s=None
            for n,H in zip(T,gens):s=add(s,mul(n,reduction(H,p),p,d),p,d)
            ts[T]=s
        for l in (2,3,5,7):
            if k%l==0 and l not in proof:
                multiples={mul(l,P,p,d) for P in pts}
                if all(add(g,Q,p,d) not in multiples for Q in ts.values()):proof[l]=p
        if allowed:
            prev=len(allowed)
            good={mul(odd,P,p,d) for P in image(a,b,c,p)}
            h=mul(odd,g,p,d)
            small=set()
            for T,v in ts.items():
                pt=mul(odd,v,p,d)
                for n in range(k):
                    if pt in good:small.add((n,T))
                    pt=add(pt,h,p,d)
            new=mod*k//gcd(mod,k)
            allowed={(m,T) for n,T in allowed for m in range(n,new,mod) if (m%k,T) in small}
            if len(allowed)*mod<prev*new:steps.append((p,new,len(allowed)))
            mod=new
        if not allowed and all(mod%l or l in proof for l in (2,3,5,7)):return (d,proof,steps)
    return None
def rotations(t):
    return [t[i:]+t[:i] for i in range(3)]
if __name__=='__main__':
    rows=[ast.literal_eval(l) for l in Path('least357.log').read_text().splitlines() if l.startswith('(')]
    data=getdata({a*b*c*c for t in rows for a,b,c in rotations(t)})
    for t in rows:
        hit=next((x for u in rotations(t) if (x:=test(u,data,u.index(t[0])))),None)
        print(t,'excluded' if hit else 'unresolved',hit or '',flush=True)
