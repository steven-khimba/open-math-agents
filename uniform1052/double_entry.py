"""Candidate smaller base for two external entries at determinant three."""
from cube import F,lib,prod,Counter,integer_nthroot
from itertools import product
def smaller(pair,stats):
    L=F(3,2) if pair else F(2)
    banned={3,5} if pair else set()
    bases={x for x in range(3,201,2) if x not in banned and lib['could_be_prime'](x)}
    stack=[(2,F(1),(),int(pair))]
    while stack:
        seen,A,R,d=stack.pop()
        b=len(R)
        stats['prefix']+=1
        H=int(F(2*b+42+2*d)/(1-A/L))+1
        stats['prefix H']=max(stats['prefix H'],H)
        lo=max(201,(seen+3)//2)
        hi=(H+2)//2
        if lo<=hi:
            assert 2*b+42+2*d<lo
            for tags in product(range(3),repeat=b+d):
                P=prod(r**a for r,a in zip(R+(3,)*d,tags))
                t=8*P
                while t<lo**3:t*=2
                while t<4*hi**3:
                    u=int(integer_nthroot(t,3)[0])
                    assert u**3<=t<(u+1)**3
                    for x in range(max(lo,u-2*b-46),min(hi,u)+1):
                        if t*A.numerator**2*L.denominator**2>x**3*A.denominator**2*L.numerator**2:continue
                        if x%2 and lib['could_be_prime'](x):bases.add(x)
                    t*=2
        if H>seen:
            for p,children,c,_ in lib['next_vertices'](3,d,banned,R,seen,H):
                B=A*F(p+1,p)
                if B<L:
                    stack.append((p,B,tuple(sorted([x for x in R if x not in children]+[p])),d-c))
    return bases
if __name__=='__main__':
    for pair in (True,False):
        stats=Counter()
        X=smaller(pair,stats)
        print(pair,stats,len(X),max(X),flush=True)
