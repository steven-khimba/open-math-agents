"""Intersect pairs of residue classes at a common large coefficient prime."""
import variable_cusp as V
from variable_cusp import *
def paired(t,p,indices=(1,2),limit=30,split=None):
    extra=[4*k*p-1 for k in range(1,limit+1) if all((4*k*p-1)%i for i in range(2,isqrt(4*k*p-1)+1))]
    V.qs=qs[:20]+extra
    forced={2:0,**{r:i for i,u in enumerate(t) for r,e in primepowers(abs(u)) if r!=2}}
    data=[prep(t,i,forced,{2:1,p:1}) for i in indices]
    assert all(z and z[3]==2*p for z in data)
    control=t==(2,-113,1) and indices==(1,2) and p==113
    if control:
        assert 2*2**4-113+3**4==0
        for (d,G,ts,M,tests),sign,j in zip(data,(1,-1),(1,0)):
            v=(sign%M,0,j)
            for k,S in tests:
                assert ((sign%k,0,j) in S)==(k!=113)
    domains=None
    if split is None:split=[14797,16573,21661,21821,38737]
    for q in split+extra:
        assert all(q%i for i in range(2,isqrt(q)+1))
        if prod3(t)%q==0:continue
        maps=[]
        for d,G,ts,M,tests in data:
            N=len(points(q,d%q))
            assert len(G)==2 and N%M==0
            base=next(S for k,S in tests if k==p)
            out={}
            for r in base:
                for a,b in product(range(2),repeat=2):
                    v=(r[0]+a*p,r[1]+b*p,r[2])
                    if not all(tuple(n%k for n in v[:-1])+(v[-1],) in S for k,S in tests):continue
                    R=reduction(ts[v[-1]],q)
                    for n,g in zip(v,G):R=add(R,mul(n,reduction(g,q),q,d),q,d)
                    out.setdefault(mul(N//M,R,q,d),set()).add(v)
            maps.append((out,N//M))
        if control:
            # The true quartic point (2,1,3) fails only the extra 113 test.
            assert (2,1,3) in allimages(t,q)
            for i,(d,G,ts,M,tests),sign,j in zip(indices,data,(1,-1),(1,0)):
                X,Y=reduction(G[0],q)
                P=add((X,sign*Y%q),reduction(ts[j],q),q,d)
                assert P==project(rotations(t)[i],rotations((2,1,3))[i],q)
        now=set()
        for v in allimages(t,q):
            slots=[]
            for i,z,(out,mult) in zip(indices,data,maps):
                P=project(rotations(t)[i],rotations(v)[i],q)
                slots.append(out.get(mul(mult,P,q,z[0]),()))
            now.update(product(*slots))
        domains=now if domains is None else domains & now
        print(q,len(now),len(domains),flush=True)
        if not domains:return True
    print("residual",set(tuple(tuple(n%p for n in v[:-1]) for v in pair) for pair in domains))
    return False
def prod3(t):return t[0]*t[1]*t[2]
if __name__=='__main__':print('excluded',paired((2,-113,1),113))
if __name__=='__main__':
    p=239
    V.qs=qs[:20]+[3823]
    assert all(3823%i for i in range(2,isqrt(3823)+1))
    print('excluded 239',V.solve((1,-239,-1),limit=3823,bound={2:4,3:1,p:1}))
