"""Check the core payment bound using actual external inputs on known cuts."""
from collections import Counter
from math import gcd,prod
from fractions import Fraction
from sympy import factorint
from check_nested133 import audit,val
number=146361946186458562560000
blocks={int(p):int(p**e) for p,e in factorint(number).items()}
a=val(number)
counts=Counter()

def test(top,low,strict,V,U,T,oldH,I,M,B,t,Q,m,S,O,Nin,R,L,J,A,G,b,c,y,k,n,d,result,common):
    if strict or k!=1: return
    P=set(top[1:-1])
    F=set(low[1:-1])
    ab=lambda rows:prod(Fraction(blocks[i]+1,blocks[i]) for i in rows)
    vp=ab(P)
    lower=ab(F)
    Y=gcd(Nin,lower.numerator)
    H=Nin//Y
    Aout=lower.numerator//Y
    K=O//gcd(O,lower.denominator)
    u,v=val(K),val(Aout)
    beta=a+1-u-v
    E=Fraction(O,Nin)*lower
    r=E.numerator-E.denominator
    g=gcd(R,r)
    Z=Y*r//g
    assert gcd(H,r)==1 and Z>K and gcd(Y,g)==1
    assert Fraction(V,U)*vp==Fraction(O,Nin)
    # Product from F into P can be smaller than Y on real examples.
    Yp=prod(int(p**e) for i in F for p,e in factorint(blocks[i]+1).items() if p in P)
    actual=vp.denominator//Yp
    assert vp.denominator==Yp*actual
    c2=val(V)
    scale=2**(a+beta+c2-1)*Aout*Y
    basic=actual//gcd(H,actual)
    assert V%(2**c2*basic)==0
    assert 2*number==prod(x+1 for x in blocks.values())
    assert number>scale*vp.denominator*basic
    counts['pairs']+=1
    j=2**v
    h=gcd(g,Z**j)
    forced=Z**j//h
    minimal=forced//gcd(H,forced)
    bound=scale*Y*forced*minimal
    assert minimal%((r//g)**j//h)==0
    assert bound*H*Aout>2**(a+beta)*Z**(2*j)
    if bound>=number: counts['core bound excludes']+=1
    if v==1:
        assert len(F)==1 and g==1
        assert bound>=2**(a+beta)*Aout*Z**4
    if v==2: assert lower<=Fraction(4,3) or len(F)==1
    assert 16*bound>3*2**(5*a-3*beta)
    if beta==0:
        counts['full coverage v='+str(v)]+=1
        assert r==2**a-1 and H<=2**a+1
        if v==1: assert bound>128*2**(5*a)
        if v>=2:
            assert Z>=2**a if v==2 else Z>K
            assert bound>2**(8*a-3)

audit(number,observe=test)
print(dict(counts))
for u in range(2,257):
    for v in range(3,257):
        assert u*2**v>=4*(u+v-1)
        if u+v-1>=6: assert 2*u*2**v-v-1>=8*(u+v-1)-3
for a in range(6,257):
    assert 162*(2**a-1)**4>128*2**(4*a)
print("Exponent comparisons passed")
