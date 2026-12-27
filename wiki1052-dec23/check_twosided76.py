from sympy import symbols, cancel, expand, Rational as F
T,U,M,a,m,R,S,D,r,I,P,Q,K=symbols('T U M a m R S D r I P Q K')
L=D/r**2
J=T*I*L*r-M*m*R
defect=(I**2*T**2*L-U*J)/(M*a*m)
assert cancel((U*R/a-T*I*L*S/m-defect).subs(U,(I*T+M*a*S)/r))==0
print("Scaled comparison holds with integral D/r")
x,w,q,p,s,e,l,j=symbols('x w q p s e l j')
h=F(1,2)-e
assert expand(3*(F(1,2)+w)-(1+x)-(4*w+q)).subs(x,F(1,2)-w-q)==0
assert expand(1+p-2*h-(p+2*e))==0
B,V,P0,P1,A,delta,La=symbols('B V P0 P1 A delta La')
kappa=B/V**2
xi3=La*kappa/(A*P0**3*P1**2)
assert cancel(xi3*(P0*V*P1)**3+La*delta-La*(P1*V*B/A+delta))==0
for expr,den in [(T**3*xi3**2/(La*Q)**3,La*Q**3*P0**6*P1**4),
                 (U**3*xi3/(Q*I**2)**3,Q**3*I**6*P0**3*P1**2),
                 (T*U*xi3/(La*Q**2*I**2),Q**2*I**2*P0**3*P1**2)]:
    assert cancel(expr*den).as_numer_denom()[1].free_symbols <= {A,V}
for coeffs,bound in [([4,4,6,4],6),([6,3,3,2],6),([2,2,3,2],3)]:
    assert max(coeffs)==bound
assert F(1,2)-F(1,48)>F(1,4)+3*F(1,48)
assert 12*F(1,48)==F(1,4)
print("Cubic normalisation, three denominator bounds and endpoint margins passed")
