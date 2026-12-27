"""Audit exact reduced denominators. Path enumeration is shared with Nested133."""
from collections import Counter
from fractions import Fraction
from math import gcd,isqrt,prod
from sympy import factorint
from check_nested133 import audit,val
number=146361946186458562560000
blocks={int(p):int(p**e) for p,e in factorint(number).items()}
def abundance(rows):
    return prod(Fraction(blocks[i]+1,blocks[i]) for i in rows)
def paid(sources,targets):
    return prod(int(p**a) for i in sources for p,a in factorint(blocks[i]+1).items() if p in targets)
stats=Counter()
def test(top,low,strict,V,U,T,H,I,M,B,t,Q,m,S,O,Nin,R,L,J,A,G,b,c,y,k,n,d,result,common):
    if strict: return
    P=set(top[1:-1])
    F=set(low[1:-1])
    delta=abundance(P)-1
    assert delta==Fraction(B,Q)
    D=Fraction(O,Nin)
    E=D*abundance(F)
    assert E-1==Fraction(b*y,Nin*J)
    rho=(D-1)/(E-1)
    assert rho==Fraction(c,b*y)
    N,Z=rho.numerator,rho.denominator
    Y=gcd(Nin,abundance(F).numerator)
    # A target outside both sets can be paid by both. Use the mixed product.
    below=abundance(F)
    X=gcd(O,below.denominator)
    K=O//X
    Aout=below.numerator//Y
    Jin=below.denominator//X
    assert E.numerator==K*Aout and E.denominator==(Nin//Y)*Jin
    b0=E.numerator-E.denominator
    g=gcd(R,b0)
    assert Z==Y*(b0//g) and N==Jin*(R//g)
    gap=Aout*Y-X*Jin
    assert gap%g==0 and (Z-N)*g==K*gap
    assert gcd(Z,E.numerator)==1 and gcd(Y,g)==1
    assert gcd(Z,Jin)==1
    assert (Z-N)%K==0
    target=(D-1)/E*(1-rho**(k-1))
    assert Fraction(result,d*b**k)==t*Q*E/(E-1)*(delta-target)
    if k==1:
        stats['pairs']+=1
        Yp=paid(F,P)
        assert delta.denominator%Yp==0
        residual=delta.denominator//Yp
        assert residual==paid(set(blocks)-P-F,P)
        if Y!=Yp: stats['lower payment outside upper path']+=1
        if g==1: stats["coprime defects"]+=1
        if gcd(g,Z)==1: stats["no power cancellation"]+=1
        if residual<Y**2: stats["fails lower payment alone"]+=1
        if isqrt(residual)**2!=residual: stats['residual nonsquare']+=1
        q=delta.denominator
        if q%Y or q//Y<Z**2//gcd(g,Z**2): stats['fails denominator size']+=1
        j=2
        while Y*Z**j//gcd(g,Z**j)<q: j+=2
        if Y*Z**j//gcd(g,Z**j)!=q: stats['no even exponent fits']+=1
    if k>=2:
        coeff=Y*Z**(k-1)//gcd(g,Z**(k-1))
        assert coeff==Z**k//gcd(Z**k,b0)
        if coeff!=Y*Z**(k-1): stats["actual power cancellations"]+=1
        assert target.denominator%coeff==0
        assert Aout%(target.denominator//coeff)==0
        assert target.numerator%Jin==0
        assert target==Fraction(g*N*((Z-N)//K)*sum(Z**(k-2-i)*N**i for i in range(k-1)),Aout*Y*Z**(k-1))
        stats['denominator tests']+=1
audit(number,observe=test)
print(dict(stats))
