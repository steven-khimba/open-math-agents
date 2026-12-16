"""Find possible centres h for a monic quadratic (t-h)^2-z.
Both Laurent coefficients of u^-1 and u^-2 must vanish for P(u+h)/(u²-z)^1.5.
Otherwise the square root discrepancy grows as u² or u."""
from tail import polynomial
import sympy as s
from math import comb
w,z=s.symbols('w z')
def residuals(n):
    terms=polynomial(n)
    out=[]
    for j in (2,1):
        f=0
        for i,c in enumerate(terms):
            for r in range((2*i+1-j)//2+1):
                m=j+2*r
                f+=c*comb(2*i+1,m)*s.Rational((2*r+1)*comb(2*r,r),4**r)*z**r*w**((2*i+1-m)//2)
        out.append(s.Poly(f,w,z).clear_denoms()[1].as_expr())
    return out # first coefficient has h factored out; w=h²
def search(n):
    f,g=residuals(n)
    print(n,'unshifted rational z:',s.ground_roots(g.subs(w,0),z),flush=True)
    res=s.resultant(f,g,z)
    assert res!=0
    R=s.Poly(res,w)
    p={7:19,15:41,23:71}[n]
    assert R.LC()%p and all(R.eval(i*i%p)%p for i in range((p+1)//2))
    print('no shifted rational centre, resultant degree',R.degree(),'prime',p)
if __name__=='__main__':
    for n in (7,15,23):search(n)
