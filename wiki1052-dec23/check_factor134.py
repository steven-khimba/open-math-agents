"""Audit the second divisor and candidate zero conditions in Factor134."""
from collections import Counter
from fractions import Fraction
from sympy import symbols, expand
from check_nested133 import audit,val
from math import gcd

def vp(x,p):
    assert x>0
    e=0
    while x%p==0:
        x//=p
        e+=1
    return e
def geom(x,y,h):
    return sum(x**i*y**(h-1-i) for i in range(h))
counts=Counter()
minimum={}
def test(top,low,strict,V,U,T,H,I,M,B,t,Q,m,S,O,Nin,R,L,J,A,G,b,c,y,k,n,d,result,common):
    assert Q%y==0
    geom_sum=geom(c,b*y,k-1)
    assert y*result==d*b**(k-1)*(t*S*L*G+m*H*B*c)-y*t*L*n*c*G*geom_sum
    div=gcd(t*L,d*b**(k-1)*m*H*B*c)
    div//=gcd(div,y)
    assert result%div==0 and div%common==0
    counts['all tests']+=1
    if div>common:
        counts['improved general divisor']+=1
    if strict:
        if M*H*R==t*O:
            prefix=M//m
            assert prefix%2==0 and (B-prefix*S)%y==0
            correction=(B-prefix*S)//y
            assert correction%2==1
            bracket=d*b**(k-1)*(prefix*S*A+correction*J*(O//L))-prefix*n*c*G*geom_sum
            assert bracket%2==1 and prefix*result==t*L*bracket
            exact=t*L//gcd(t*L,prefix)
            assert result%exact==0
            counts['strict minimal core tests']+=1
            if exact>common:
                counts['improved minimal bound']+=1
        return
    assert m==M and B==S and M*H*R==t*O and c==J*R
    assert val(L)>=2
    P=d*b**(k-1)*B*A-n*c*G*geom(c,b*y,k-1)
    assert result==t*L*P
    counts['degree tests']+=1
    assert common==L
    if t>1:
        counts['nontrivial t']+=1
    if k==1:
        assert P==B*A
        p=low[-1]
        assert Q%p==0 and gcd(p,c*G*L)==1
        assert vp(B,p)==vp(M,p)
        assert vp(b,p)>=vp(A,p)
        degree=Fraction(vp(Q,p)+vp(b,p)-vp(A*B,p),vp(y,p)+vp(b,p))
        counts["all-degree pairs"]+=1
        if degree.denominator==1 and degree>1 and val(int(degree)-1)==val(A):
            counts["candidate pairs"]+=1
            assert Q%(y**int(degree))==0
        if vp(Q,p)<(1+2**val(A))*vp(y,p):
            counts["pairs excluded by length inequality"]+=1
    elif val(k-1)!=val(A):
        assert val(P)==min(val(k-1),val(A))
        counts['excluded by binary test']+=1
    else:
        p=low[-1]
        assert c%p and G%p
        if vp(Q,p)!=k*vp(y,p)+(k-1)*vp(b,p)+vp(A*B,p):
            assert P
            counts['excluded by marked prime']+=1
        else:
            counts['passed both necessary tests']+=1
    if k>1:
        assert val(geom(c,b*y,k-1))==val(k-1)
        p=low[-1]
        assert c%p and G%p
        m1=vp(d*b**(k-1)*B*A,p)
        m2=vp(n,p)
        if m1!=m2:
            assert vp(abs(P),p)==min(m1,m2)
    if not P:
        counts['zero']+=1
    if P:
        extra=val(A) if k==1 else min(val(A),val(k-1))
        assert abs(result)%(t*L*2**extra)==0
        ratio=abs(result)//(t*L*2**extra)
        category='one' if k==1 else 'higher'
        record=(ratio,top,low,k,t,L,A,result)
        if category not in minimum or minimum[category]>record:
            minimum[category]=record
x,y=symbols('x y')
for k in range(1,33):
    assert expand(y**(k-1)-x**(k-1)-(y-x)*geom(x,y,k-1))==0
print("Difference factorisation checked through degree 32")
audit(146361946186458562560000,observe=test)
print(dict(counts))
print(minimum)
