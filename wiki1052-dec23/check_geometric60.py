"""Exact fraction and valuation checks, plus floating checks of log inequalities."""
from fractions import Fraction as F
from math import gcd,prod,log2
from sympy import factorint
def val(n,q):
    e=0
    while n%q==0:n//=q;e+=1
    return e
assert __debug__
counts=[0]*5
def check(n):
    rows=sorted((int(q**e),int(q),int(e)) for q,e in factorint(n).items())
    m=len(rows)
    C=2*log2(m+2)+2
    suffix=[F(1)]
    for x,q,e in reversed(rows):
        suffix.append(suffix[-1]*F(x+1,x))
    suffix.reverse()
    B=suffix[0].denominator
    z={}; chosen=[]; losses=[]; activated=1
    for i,(x,q,e) in enumerate(rows):
        counts[1]+=1
        L,I=suffix[i].as_integer_ratio()
        LL,II=suffix[i+1].as_integer_ratio()
        D=L-I; DD=LL-II; T=x+1
        J=gcd(I,x); K=J*gcd(L,T); U=T//(K//J)
        assert K*II==I*T and K*LL==L*x and D*T==I+D+K*DD
        assert gcd(I,U)==gcd(gcd(I,U),D+K*DD)
        z[q]=F(val(J,q),e)
        if J>1:activated*=e
        b=log2(I)+C; bb=log2(II)+C
        p=2-bb/b
        t=log2(D)/b; tt=log2(max(1,DD))/bb
        if U==1:
            c,key=F(1),None
        else:
            c,key=min((F(val(I,r),val(I,r)+s),r) for r,s in factorint(U).items())
            if not c:counts[2]+=1
            if c:counts[3]+=1
            if len(factorint(U))>1:counts[4]+=1
        assert float(c+z[q])+2*t<=4*min(p,1)+2*tt+1e-10
        chosen.append((c,key));losses.append(min(p,1))
    costs=[c or z[key] for c,key in chosen]
    assert prod(costs)*activated>=1
    G=activated**(1/m)
    assert sum(losses)+1e-10>=m/(4*G)
    assert log2(n)<=18*(log2(B)+C)*(2-1/(4*G))**m
    counts[0]+=1
for n in [*range(2,30001),87360,146361946186458562560000,2**40*3**25*5**15*7**8*11**3*13*19]:
    check(n)
print('integers, rows, zero fractions, positive overlap fractions, multiple targets',*counts)
assert min(counts)>0
