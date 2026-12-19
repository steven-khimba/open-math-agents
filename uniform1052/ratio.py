"""Screen chains with q <= K times the least base."""
from chain import *
from math import isqrt

def screen_ratio(K,stats):
    assert 1<=K<=2**15
    L=F(2)
    bases={q for q in range(3,201,2) if lib['could_be_prime'](q)}
    stack=[(2,F(1),())]
    while stack:
        seen,A,R=stack.pop()
        stats['prefix']+=1
        H=int(F(2*len(R)+14+64)/(1-A/L))+1
        stats['prefix H']=max(stats['prefix H'],H)
        lo=max(201,(seen+3)//2)
        hi=K*((H+2)//2)
        if lo<=hi:
            for i in range(len(R)+1):
                for sub in combinations(R,i):
                    P=prod(sub)
                    t=4*P
                    while t<lo:t*=2
                    while t<2*hi:
                        # q in [t*A/L,t), unseen cost at most log2(t/P)
                        cost=(t//P).bit_length()-1
                        low=max(lo,int(t*A/L)+1,t-2*K*cost)
                        for q in range(low,min(hi,t-1)+1):
                            if q%2 and lib['could_be_prime'](q):bases.add(q)
                        t*=2
        if H>seen:
            for p,children,c,_ in lib['next_vertices'](3,0,set(),R,seen,H):
                B=A*F(p+1,p)
                if B<L:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p]))))
    return bases

def verify(K):
    stats=Counter()
    bases=screen_ratio(K,stats)
    print(K,stats,len(bases),max(bases),flush=True)
    for q in sorted(bases):
        C=q.bit_length()
        A=F(2**C,q)
        fail=gap(q,(A,{q},0,C),stats,20)
        if fail:
            stats['exceptions']+=1
            r=max(3,isqrt(2*q*q//(2**C))+1,(q+K-1)//K)
            while core_screen(q,0,False,C,r):
                assert r<q
                if lib['could_be_prime'](r):
                    stats['end checks']+=1
                    assert fixed_end(q,r) is None,(q,r,fixed_end(q,r))
                r+=1
            print('excluded by core',q,'threshold',r,flush=True)
    print(stats)

def fixed_end(q,r,h=0,pair=False):
    C=(q//3**h).bit_length()
    target=F(2**C*3**h,q)
    banned={q,r}|({3,5} if pair else set())
    stack=[(2,F(1),(),h,C)]
    while stack:
        seen,A,R,d,c=stack.pop()
        if c<2 or A>=target:continue
        hi=2*q-2
        if A*F(hi+2,hi+1)**(c-2)*F(q*q+1,q*q)*F(r**2+1,r**2)>=target:
            if c==2:
                # The only two remaining rows would have bases q and r.
                x=r*r
                assert A*F(q*q+1,q*q)<target
                while A*F(x+1,x)*F(q*q+1,q*q)>=target:
                    W=target/A*F(x,x+1)
                    if W>1:
                        y=1/(W-1)
                        if y.denominator==1 and y>=q*q:
                            while y%q==0:y/=q
                            if y==1:return seen,A,R,d,c
                    x*=r
            else:
                return seen,A,R,d,c
        for z in range(d+1):
            for p,children,k,w in lib['next_vertices'](r,hi.bit_length(),banned,R+((3,) if z else ()),seen,hi):
                if pair and (3 in children)!=bool(z):continue
                if w<=c-2:
                    stack.append((p,A*F(p+1,p),tuple(sorted([x for x in R if x not in children]+[p])),d-z,c-w))

if __name__=='__main__':
    import sys
    verify(int(sys.argv[1]))
