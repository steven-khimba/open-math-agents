"""Force two base-331 digits of all four exponents by unique coset intersections."""
from log_lift import *
r=331
target=[5,3,2,2]
assert 2**5*331**2==151**3+251**2
def check(P,G,S,E):
    assert (P,G,S)==([2,151,251,331],[0,1,2,0],[1,-1,-1])
    for j in [1,2]:
        step=L*r**(j-1)
        H={}
        for l in reversed(aux(r**j)):
            assert (step*r)%(l-1)==0
            D=group_custom(l,step)
            Z=list(S)
            for p,g,e in zip(P,G,E):Z[g]=Z[g]*pow(p,e,l)%l
            a=-Z[0]*pow(Z[1],-1,l)%l;b=-Z[2]*pow(Z[1],-1,l)%l
            pairs=[(i,D[y]) for x,i in D.items() if (y:=(a*x+b)%l) in D]
            if len(pairs)!=1:continue
            u,v=pairs[0]
            d=[D[pow(p,step,l)] for p in P]
            assert insert(H,[d[0],0,-d[2],d[3],u],r)
            assert insert(H,[0,d[1],-d[2],0,v],r)
            print('level',j,'prime',l,'rank',len(H))
            if len(H)==4:break
        assert len(H)==4
        w=[0]*4
        for i in reversed(range(4)):
            w[i]=(H[i][-1]-sum(a*b for a,b in zip(w,H[i])))%r
        E=[e+step*x for e,x in zip(E,w)]
        assert all((e-t)%r**j==0 for e,t in zip(E,target))
        print('forced',E)
    u=pow(151,(r-1)*E[1],r**3)
    v=pow(251,(r-1)*E[2],r**3)
    print('opposite powers',u,v)
    assert u!=v
def group_custom(l,step):
    for b in range(2,l):
        g=pow(b,(l-1)//r,l)
        if g!=1:break
    D={pow(g,j,l):j for j in range(r)}
    assert len(D)==r and all(pow(x,r,l)==1 for x in D)
    return D
if __name__=='__main__':
    rows=list(open('four500.left'))
    assert len(rows)==2
    for line in rows:check(*parse(line))
