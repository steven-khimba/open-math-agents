from sympy import symbols, cancel, expand, diff
T,Q,I,Tp,M,m,a,P0,R0,R1,a1,j=symbols('T Q I Tp M m a P0 R0 R1 a1 j')
P=(M*a*m-Tp)/(Q*I)
C=Tp**2/(Q*I**2)
G=R0/(a*P0)
H0=Tp*P*G/I+Tp*R1/(a1*I)-j/I
assert cancel(H0+C*G-(Tp*M*m*R0/(Q*I**2*P0)+Tp*R1/(a1*I)-j/I))==0
D,v,s,B,J,N,h,W,e=symbols('D v s B J N h W e')
def psi(b,d):
    return D*(v*b*b+s*d*d)+(C*N-h*D)*b*d
assert expand(psi(B*W+e,J*W).subs(W,0)-D*v*e**2)==0
print("Small constant and extended prefix residue passed")
z,x,L,V=symbols('z x L V')
mu=(s/z**2-v)/C
nu=s/(C*z**3)
tau=nu/z
rho=L/(mu*V)
sig=L*nu/mu**2
gap=L*x/(rho*V+sig*x)+(v*x+s/(z+x)-s/z)/C
for n in range(3):
    assert cancel(diff(gap,x,n).subs(x,0))==0
assert cancel(diff(gap,x,3).subs(x,0)/6-(nu**2/mu-tau))==0
assert cancel(nu**2/mu-tau-nu*v/(C*z*mu))==0
print("Affine match and positive cubic discrepancy passed")
k,d,t=symbols('k d t')
assert cancel((1/(k+d*t)-1/k+d*t/k**2)-d**2*t**2/(k**2*(k+d*t)))==0
assert cancel((Q*I/Tp)*P+1-M*a*m/Tp)==0
print("Reciprocal expansion and short denominator cancellation passed")
