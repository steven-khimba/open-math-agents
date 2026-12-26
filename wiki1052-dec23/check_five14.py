"""Finite algebra tests only. No verification of the height inputs."""
from math import gcd
from sympy import Poly, QQ, symbols, rem
if not __debug__:
    raise RuntimeError("Enable assertions")
x,C=symbols('x C')
q=x**6-x**3+C
r=rem((x*x-x+1)**4,q,x).expand()
assert r.coeff(x,5)==-15 and r.coeff(x,4)==15
print('quartic remainder',r)
cases=pairs=0
for N in range(1,14):
    g=1
    while N%(3*g)==0:
        g*=3
    s=N//g
    for b in range(N):
        if gcd(b,N)!=g:
            continue
        X=Poly(2**b*x**N,x,domain=QQ)
        theta=Poly(2**(b//g)*x**s,x,domain=QQ)
        Q=X**2-X+1
        assert Q.is_irreducible
        roots=[Poly(1,x,domain=QQ)]
        for _ in range(6*g-1):
            roots.append((roots[-1]*theta).rem(Q))
        assert len(set(roots))==6*g
        assert (roots[-1]*theta).rem(Q).as_expr()==1
        for j,R in enumerate(roots):
            S=roots[-j]
            quotient,remainder=(R*S-1).div(Q)
            assert remainder.is_zero
            if R.nth(0) and R.degree():
                assert R in (X-1,1-X)
            residues={i%N for (i,),_ in R.terms()}
            assert len(residues)==1
            if residues!={0}:
                assert not residues.intersection({i%N for (i,),_ in S.terms()})
            elif R.degree() or S.degree():
                assert R+S in (Poly(1,x,domain=QQ),Poly(-1,x,domain=QQ))
                assert quotient.as_expr()==-1
            pairs+=1
        cases+=1
print(cases,'subdivisions and',pairs,'inverse root pairs')
checked=0
for j in range(1,501):
    h=1<<(3**j).bit_length()
    if h-2<3**j:
        assert j==1 and h==4
    checked+=1
print(checked,'surplus inequalities including sole exceptional index')
