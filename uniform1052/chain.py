"""One external copy into the least repeated base of a nonunit component."""
from square import F,Counter,lib,combinations,prod
def screen(pair,stats):
    L=F(3,2) if pair else F(2)
    banned={3,5} if pair else set()
    bases={q for q in range(3,201,2) if q not in banned and lib['could_be_prime'](q)}
    stack=[(2,F(1),(),int(pair))]
    while stack:
        seen,A,R,d=stack.pop()
        stats['prefix']+=1
        H=int(F(2*len(R)+14+2*d+50)/(1-A/L))+1
        stats['prefix H']=max(stats['prefix H'],H)
        lo=max(201,(seen+3)//2)
        hi=(H+2)//2
        if lo<=hi:
            for i in range(len(R)+1):
                for sub in combinations(R,i):
                    for extra in range(d+1):
                        P=prod(sub)*3**extra
                        t=P
                        while t<lo:t*=2
                        while t<2*hi:
                            for q in range(max(lo,t-50),min(hi,t-1)+1):
                                if q%2 and lib['could_be_prime'](q):bases.add(q)
                            t*=2
        if H>seen:
            for p,children,c,_ in lib['next_vertices'](3,d,banned,R,seen,H):
                B=A*F(p+1,p)
                if B<L:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p])),d-c))
    return bases

def gap(q,data,stats,minimum=1):
    A,banned,d,cost=data
    stack=[(2,A,(),d,1,cost)]
    while stack:
        seen,A,R,d,m,cost=stack.pop()
        stats['gap states']+=1
        a=max(minimum,cost-1)
        T=F(2<<a,(1<<a)+1)
        if A>=T:
            assert A==T
            return seen,R,d,m,a
        H=int(F(2*len(R)+8+2*d+2*m)/(1-A/T))+1
        stats['max H']=max(stats['max H'],H)
        if H<=seen:continue
        for c in range(d+1):
            for p,children,h,w in lib['next_vertices'](q,m,banned,R+((3,) if c else ()),seen,H):
                if 3 in banned and (3 in children)!=bool(c): continue
                B=A*F(p+1,p)
                if B<2:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p])),d-c,m-h,cost+w))

def test(pair,bases=None,stats=None):
    if stats is None:stats=Counter()
    if bases is None:bases=screen(pair,stats)
    print(pair,stats,len(bases),max(bases),flush=True)
    for q in sorted(bases):
        for h in range(int(pair)+1):
            C=0
            A=F(3**h,q)
            while A<=1:
                A*=2
                C+=1
            if C<2:continue
            if pair:A*=F(4,3)
            if A>=2:continue
            banned={q}|({3,5} if pair else set())
            stats['search']+=1
            fail=gap(q,(A,banned,int(pair)-h,C+2*int(pair)),stats)
            if fail:
                stats['core checks']+=1
                assert not core_screen(q,h,pair,C,q),(q,h,fail)
    print(pair,stats,flush=True)

def core_screen(q,h,pair,C,minbase):
    target=F(2**C*3**h,q)
    banned={q}|({3,5} if pair else set())
    stack=[(2,F(1),(),h,C)]
    while stack:
        seen,A,R,d,c=stack.pop()
        if c<2 or A>=target:continue
        hi=2*minbase-2
        if A*F(hi+2,hi+1)**(c-2)*F(q*q+1,q*q)*F(minbase**2+1,minbase**2)>=target:
            return seen,A,R,d,c
        for p,children,k,w in lib['next_vertices'](3,d,banned,R,seen,hi):
            if w<=c-2:
                stack.append((p,A*F(p+1,p),tuple(sorted([x for x in R if x not in children]+[p])),d-k,c-w))

if __name__=='__main__':
    test(True)
    # Unpaired chains are handled by ratio.py or forest.cpp.
