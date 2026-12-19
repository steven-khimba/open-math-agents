"""One base with three external payments, and optionally the closed pair."""
from square import F,lib,Counter,prod,combinations,factors
from sympy import integer_nthroot
if not __debug__:raise RuntimeError('Assertions required')
def screen(pair,stats):
    L=F(3,2) if pair else F(2)
    banned={3,5} if pair else set()
    bases={q for q in range(3,201,2) if q not in banned and lib['could_be_prime'](q)}
    stack=[(2,F(1),(),int(pair))]
    while stack:
        seen,A,R,d=stack.pop()
        b=len(R)
        stats['prefix']+=1
        H=int(F(2*b+26+2*d)/(1-A/L))+1
        stats['prefix H']=max(stats['prefix H'],H)
        lo=max(201,(seen+3)//2)
        hi=(H+2)//2
        if lo<=hi:
            assert b+13<=lo//2
            for i in range(b+1):
                for sub in combinations(R,i):
                    for extra in range(d+1):
                        P=prod(sub)*3**extra
                        t=2*P
                        while t<lo**3:t*=2
                        while t<2*hi**3:
                            u=int(integer_nthroot(t,3)[0])
                            assert u**3<=t<(u+1)**3
                            for q in range(max(lo,u-i-13),min(hi,u)+1):
                                if q%2 and lib['could_be_prime'](q):bases.add(q)
                            t*=2
        if H>seen:
            for p,children,c,_ in lib['next_vertices'](3,d,banned,R,seen,H):
                B=A*F(p+1,p)
                if B<L:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p])),d-c))
    return bases

def search(q,pair,h,stats):
    C=(q**3//3**h).bit_length()
    T=F(2**C*3**h,q**3)
    if T*(F(4,3) if pair else 1)>=2:return
    banned={q}|({3,5} if pair else set())
    stack=[(2,F(1),(),C,None,0,h)]
    while stack:
        seen,A,R,c,e,spent,d=stack.pop()
        stats['states']+=1
        if A==T:
            assert e is not None and c==0
            if spent!=e-3:continue
            print('match',pair,q,e,R,spent,d,flush=True)
            stats['matches']+=1
            continue
        if not c:continue
        H=int(F(c)/(1-A/T))+1
        stats['max H']=max(stats['max H'],H)
        if H<=seen:continue
        if e is None:
            k=spent+3
            x=q**k
            while x<=H:
                if x>seen:
                    B=A*F(x+1,x)
                    w=1 if k%2==0 else ((q+1)&-(q+1)).bit_length()-1
                    if B<=T and w<=c:stack.append((x,B,R,c-w,k,spent,d))
                x*=q
                k+=1
        if c<=int(e is None):continue
        debt=e-spent-3 if e else H.bit_length()
        for z in range(d+1):
            for p,children,j,w in lib['next_vertices'](q,debt,banned,R+((3,) if z else ()),seen,H):
                if pair and (3 in children)!=bool(z):continue
                if w>c-int(e is None):continue
                B=A*F(p+1,p)
                if B<=T:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p])),c-w,e,spent+j,d-z))

def test(pair):
    stats=Counter()
    bases=screen(pair,stats)
    print(pair,stats,len(bases),max(bases),flush=True)
    for i,q in enumerate(sorted(bases)):
        if i%500==0:print(i,q,stats,flush=True)
        for h in range(int(pair)+1):search(q,pair,h,stats)
    print('complete',pair,stats,flush=True)
if __name__=='__main__':
    test(True)
    test(False)
