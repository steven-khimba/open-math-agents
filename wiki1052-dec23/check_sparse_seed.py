"""Finite tests for the exponent grouping lemma, with rational D and integer arithmetic."""
from collections import Counter
from math import gcd
from fractions import Fraction
from sympy import Poly, symbols, divisors, ZZ, QQ
if not __debug__: raise RuntimeError("Enable assertions")
x=symbols('x')
def poly(z):return Poly(z,x,domain=ZZ)
stats=Counter()
def length(f):return len(f.terms())
def check(a,delta,H,K):
    g=K.degree()
    if K.TC()<0:K=-K
    assert K.TC()==1
    # r least d with d|delta, 2Dd integral and zeta^(120d)=1.
    # Reduce x exponents modulo delta before computing the remainder.
    D=Fraction(a,delta)
    def qualifies(d):
        if (2*D*d).denominator!=1:return False
        q,h=divmod(120*d,delta)
        assert (D*h).denominator==1
        z=(-1)**q*2**int(D*h)*x**h-1
        return poly(z).rem(K).is_zero
    r=next(d for d in divisors(delta) if qualifies(d))
    assert g<=32*r
    if length(K)>5:return
    stats["sparse irreducibles"]+=1
    stats["fractional D"]+=D.denominator>1
    stats["nontrivial grouping"]+=r>1
    assert all(idx[0]%r==0 for idx,c in K.terms())
    assert K.LC()**delta==2**(a*g)
    for i in range(g+1):
        m,n=int(K.nth(i)),int(K.nth(g-i))
        assert m*n>=0 and abs(m)**delta*2**(a*(g-i))==abs(n)**delta*2**(a*i)
        if m:
            assert (abs(m)&-abs(m))**delta>=2**(a*i)
    for ell in (1,2,3,4):
        L=K**ell
        for Q in ([poly(1)] if r==1 else [poly(1),poly(1+2*x),poly(2*x-1)]):
            G=L*Q
            assert length(G)==length(L)*length(Q)
            if length(G)>5:continue
            if Q.degree():
                assert length(G)==4
                assert G.TC()<0 or all(c>0 for _,c in G.terms())
                stats['four term products']+=1
            if G.gcd(H)!=K:continue
            T=G
            for j in range(ell):
                assert T.rem(K).is_zero
                T=poly(T.diff().as_expr()*x)
            z=int(K.resultant(T))
            div=gcd(int(K.eval(1)),int(Q.eval(1)))
            assert z and z%div==0 and int(T.eval(1))%div==0
            stats["derivative tests"]+=1
            stats["repeated factors"]+=ell>1
for delta in range(1,31):
    for a in sorted(set([1,2,3,delta,2*delta,max(1,delta//2),max(1,delta//3)])):
        H=poly(1+2**a*x**delta)
        for K,e in H.factor_list()[1]:
            assert e==1
            check(a,delta,H,K)
# A genuine prime-power evaluation with common odd content. The normalised
# polynomial has a sqrt(2) coefficient, so integer coefficients are not assumed.
K=poly(1-2*x+2*x**2)
assert poly(1+4*x**4).rem(K).is_zero
K=poly(1-4*x+8*x**2)
G=5*K
assert G.eval(1)==25 and poly(1+64*x**4).rem(K).is_zero
assert G.primitive()==(5,K)
print(dict(stats))
