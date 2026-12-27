"""Exact congruence expansion and margins in Opposite82."""
from sympy import symbols, expand, cancel
m,i,T,U,B,N,k,l,V,H,D,L,A,G,rho,P,R=symbols('m i T U B N k l V H D L A G rho P R')
W=(m*T+B*N)/U
R2=(i*W+B)/m
G4=(k*V+l*H)/D
actual=m*(A*G4*L+rho*P*R2)
retained=A*L*m*k*V/D+rho*P*(i*m*T/U+B)
assert cancel(actual-retained-(m*A*L*l*H/D+rho*P*i*B*N/U))==0
print("Difference from positive residue is a sum of complementary input multiples")
b,p,g,z,x,w,j,v,y=symbols('b p g z x w j v y')
def eq(a,b): assert expand(a-b)==0
u=b+z-3-w
q=b-p-g+z+x-2
eq(b-p-v+p-w+z-1+v-2,u)
eq(b-p-g+x-y+y-1+z-1,q)
eq(w-u,(2*w-1)+(4-b-j)+(j-z))
eq(w-q,(2*w-x)+(p-w)+(4-b-j)+(j-z)+(g-2))
eq(w-u,(x-1)+2*(j-1-x/2+w)+(4-b-j)+(2-j-p)+(p-z))
eq(w-q,(1-x/2)+(j-1-x/2+w)+(4-b-j)+(p-z)+(g-2))
eq((w-u).subs({x:1,z:1}),w-1/2+(j-3/2+w)+(4-b-j))
print("Both height formulas and all five sign margins passed")
