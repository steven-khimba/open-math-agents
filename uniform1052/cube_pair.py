"""Close the cases with an additional closed pair."""
from cube import F,lib,Counter,factors

def test(q,e):
    occupied={q,3,5}
    debt=e-3
    d=1
    cost=2
    A=F(4,3)
    pending=[q**e]
    while pending:
        x=pending.pop()
        A*=F(x+1,x)
        for p,m in factors(x+1).items():
            if p==2:cost+=m
            elif p==q:debt-=m
            elif p==3:d-=m
            else:
                assert m==1 and p not in occupied
                occupied.add(p)
                pending.append(p)
    assert debt==0 and d in (0,1)
    assert A==F(2**cost,3**d*q**3)
    print(q,e,A,d,sorted(occupied),flush=True)
    stats=Counter()
    stack=[(2,A,(),d,3,cost)]
    while stack:
        seen,A,R,d,m,cost=stack.pop()
        stats['states']+=1
        a=cost-1
        T=F(2<<a,(1<<a)+1)
        assert A<T,(q,e,seen,A,R,d,m,cost)
        H=int(F(2*len(R)+8+2*d+2*m)/(1-A/T))+1
        stats['H']=max(stats['H'],H)
        if H<=seen:continue
        for c in range(d+1):
            for p,children,h,w in lib['next_vertices'](q,m,occupied,R+((3,) if c else ()),seen,H):
                if (3 in children)!=bool(c): continue
                B=A*F(p+1,p)
                if B<2:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p])),d-c,m-h,cost+w))
    print(stats,flush=True)
if __name__=='__main__':
    for q,e in [(7,3),(7,4),(11,4)]:test(q,e)
