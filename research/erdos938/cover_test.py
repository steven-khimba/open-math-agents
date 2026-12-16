"""Eliminate the auxiliary parameter in the degree 7 and 15 obstructions.
The discriminant in the witness detects collisions of distinct parameter roots."""
from sympy import symbols, expand, Poly, resultant, discriminant, QQ, factor_list
from tail import polynomial, quotient
t,x,q=symbols('t x q')
for m in (7,15):
    P=sum(c*t**(2*i+1) for i,c in enumerate(polynomial(m)))
    A=sum(QQ(c.numerator,c.denominator)*t**(2*i) for i,c in enumerate(quotient(m)))
    Q=expand(A**2*(t*t-1)**3)
    print('degree',m,'difference degree',Poly(P**2-Q,t).degree(),flush=True)
    F=Poly(resultant(P-x,Q-q,t),q,x,domain=QQ).primitive()[1]
    assert F.degree(q)==m
    Delta=Poly(discriminant(F.as_expr(),q),x,domain=QQ).primitive()[1]
    assert not Delta.is_zero
    # Sturm's theorem at the first positive Pell parameter x=P_23(5)
    X=sum(c*5**(2*i+1) for i,c in enumerate(polynomial(23)))
    assert Delta.eval(X)!=0
    count=Delta.sqf_part().count_roots(X,None)
    print('disc degree',Delta.degree(),'real zeros from',X,':',count,flush=True)
    assert count==0
