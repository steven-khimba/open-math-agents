"""Finite regression tests for the prime-degree argument. No asymptotic inference."""
from itertools import product
from sympy import primerange
def profiles(p):
    for partition in [(1,1,1,1),(2,1,1),(2,2),(3,1)]:
        choices=[[(a*p-3*d)//2 for d in range(a*p%2,a*p//3+1,2)] for a in partition]
        for F in product(*choices):
            D=[(a*p-2*f)//3 for a,f in zip(partition,F)]
            if sum(D)<4:continue
            t=[max(f,d)+1 for f,d in zip(F,D)]
            l=sum(t)
            assert l<=2*p-2,(p,F,D,t)
            if max(t)<p and l>=2*p+2-len(F):
                assert D==[1,1,1,1]
            yield 1
def check_crt(p):
    import sympy as s
    w=s.Symbol('w')
    t=w**p
    Z=(1+w)**p-t
    for u in [0,1,7]:
        c=1+p*u
        h=s.Poly((Z**4-p*u*t*Z**3).expand(),w)
        assert s.rem(h.as_expr()-(1+w)**(4*p),t,w)==0
        assert s.rem(h.as_expr()-c*w**(4*p),(1+w)**p,w)==0
        rem=s.rem(h.as_expr(),t*(1+w)**p,w).as_poly(w)
        assert (rem.nth(2*p-1)+3*u*p**2)%p**3==0
        if not u:assert (rem.nth(2*p-2)-6*p**2)%p**3==0
if __name__=='__main__':
    for p in primerange(13,100):
        if p==23:continue
        print(p,'profiles',sum(profiles(p)),flush=True)
        if p<=31:check_crt(p)
