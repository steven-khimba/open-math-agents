"""Exact identity checks only. These are not tests on unitary perfect numbers."""
from sympy import symbols, cancel, div, expand
a,G,m,V,I,T,F,R,K,P,Q,r,z = symbols("a G m V I T F R K P Q r z")
Tp=G*a*m-V*I
A=a*T*F-V*R
j=G*m*R-T*I*F
assert expand(Tp*R-a*j-A*I)==0
assert expand(T*Tp*F-A*G*m-V*j)==0
assert expand((A*r-T*R-a*P*K)-a*(T*F*r-G*z*R-P*K)+R*(T-G*a*z+V*r))==0
print("Three long-leg identities passed")
m0,m1,I0,I1,U,S0,S1,L=symbols('m0 m1 I0 I1 U S0 S1 L')
B=L*U**2
sigma=S0/I0
eps=m0*S1
zeta=m0*L/(I0**3*I1**2)
i=I0*U*I1
assert cancel((m0*B-S0)/I0-zeta*i**2+sigma)==0
assert cancel(m0*(U*I1*B+S1)-zeta*i**3-eps)==0
assert cancel(S0*U*I1+m0*S1-sigma*i-eps)==0
print("Short path composition passed")
Z,s,h0,t=symbols("Z s h0 t")
gamma=t*Z/s
h=h0/s
q,rem=div(t*Z*I**2-t*s-m*T,s*I+h0,I,domain='EX')
assert cancel(q-gamma*(I-h))==0 and not rem.has(I)
v,e,eta,g,f1,f2,f3=symbols("v e eta g f1 f2 f3")
f=(Z*(h+v/gamma)**3+h0)/m
assert cancel(f.subs(v,q)-(Z*I**3+h0)/m)==0
assert expand(g*(eta+v*e)**2-(g*eta**2+f1*v+f2*v**2+f3*v**3)-v*(2*g*eta*e-f1-v*(f2+f3*v-g*e**2)))==0
print("Affine quotient, cubic and endpoint identities passed")
lam,alpha,delta=symbols('lam alpha delta', positive=True)
poly=alpha*v**5+delta
assert expand(lam*(lam*e**3)**5-(lam**2*e**5)**3)==0
assert (lam*f**5-poly**3).diff(v).subs(v,0)==5*lam*f.subs(v,0)**4*f.diff(v).subs(v,0)
assert cancel(f.subs(v,-h*gamma)-h0/m)==0
assert poly.subs(v,0)==delta
print("Equal quarter powers and polynomial obstructions passed")
