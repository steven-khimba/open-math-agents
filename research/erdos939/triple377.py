"""Simultaneous reductions of three rank-three quotients, retaining correlations."""
from variable_cusp import *
t=(1,-29,13)
p=29
data=[prep(t,i,{29:1},{2:1,29:1}) for i in range(3)]
def test(q):
    assert q>2 and all(q%j for j in range(2,isqrt(q)+1)) and 377%q
    active={}
    for i,(d,G,ts,M,tests) in enumerate(data):
        assert M==58 and len(G)==3 and len(ts)==2 and d%q
        N=len(points(q,d%q))
        if N%p:continue
        f=N//p
        assert f%2==0
        tab=[[mul(f*j,reduction(g,q),q,d) for j in range(p)] for g in G]
        def image(v):
            R=None
            for n,row in zip(v,tab):R=add(R,row[n],q,d)
            return R
        S=next(S for k,S in tests if k==p)
        active[i]=(f,{v[:-1]:image(v[:-1]) for v in S})
    targets=set()
    for v in allimages(t,q):
        targets.add(tuple(mul(f,project(rotations(t)[i],rotations(v)[i],q),q,data[i][0])
                          for i,(f,_) in active.items()))
    return active,targets
def run():
    A,X=test(347);B,Y=test(463)
    assert len(A)==len(B)==3
    joins=[]
    for i in range(3):
        J={}
        for v,x in A[i][1].items():J.setdefault((x,B[i][1][v]),[]).append(v)
        joins.append(J)
    print('initial',len(X),len(Y),[len(J) for J in joins],flush=True)
    live=set()
    for x,y in product(X,Y):
        live.update(product(*(J.get((s,r),()) for J,s,r in zip(joins,x,y))))
    print('initial intersection',len(live),flush=True)
    for q in [811,2087,2203,2551,293,1093,1109,1213,1381,1433,1481,1489,1601,2053,2689,2909]:
        A,X=test(q)
        live={v for v in live if tuple(m[v[i]] for i,(_,m) in A.items()) in X}
        print(q,len(X),len(live),flush=True)
        if not live:return True
    print('sample',list(live)[:2])
    return False
if __name__=='__main__':print('excluded',run())
