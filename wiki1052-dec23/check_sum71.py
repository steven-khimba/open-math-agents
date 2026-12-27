"""Exact algebra and linear feasibility checks for Spread71 and Sum71."""
from sympy import symbols, cancel
from fractions import Fraction
from random import Random
a0,a1,P0,P1,R0,R1,U,B,T,Tp,Q,I,m,K,lam,r=symbols('a0 a1 P0 P1 R0 R1 U B T Tp Q I m K lam r',positive=True)
a=a0*a1
R=a0*R1+P1*R0
assert cancel(R/(a*P0*P1)-R1/(a1*P0*P1)-R0/(a*P0))==0
P=P0*U*P1
R=a0*R1+U*P1*R0
assert cancel(R/(a*P)-R0/(a*P0)-R1/(a1*P))==0
assert cancel((U*P1*B+R1)/a1-(B/U**2)*P**3/(a1*P0**3*P1**2)-R1/a1)==0
k=T*lam*Q*I**2/Tp**2
assert cancel(k*(Tp*r/(P*Q*I))**2-T*lam*(r/P)**2/Q)==0
print("Composition, leading cubic and square comparison identities passed")
rng=Random(105271)
for _ in range(5000):
    N,J,A,B,C,E,u=[rng.randint(1,1000) for _ in range(7)]
    V=N*u+E
    Z=A*V+B*N-C*N*V
    assert (u*Z+B*E)%V==0
    W=J*u-E
    Z=A*J+B*W-C*W*J
    assert (u*Z-A*E)%W==0
print("5000 two-sided prefix congruence checks passed")
# Enumerate all vertices by exact 4x4 determinants.
from itertools import combinations
from sympy import Rational as R
p,s,l,j=symbols('p s l j')
t=R(1,4)
limits=[-p,-s,-l,-j,l+j-t,p+s-2*t]
bounds=[]
def row(expr):
    return [int(4*expr.coeff(v)) for v in (p,s,l,j)]+[int(-4*expr.subs({p:0,s:0,l:0,j:0}))]
def det3(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def det4(cols):
    a,b,c,d=cols
    return (a[0]*det3(b[1:],c[1:],d[1:])-b[0]*det3(a[1:],c[1:],d[1:])
            +c[0]*det3(a[1:],b[1:],d[1:])-d[0]*det3(a[1:],b[1:],c[1:]))
for u in (t+l,2*t-s):
    for v in (t+j,2*t):
        for z in (u,v):
            cons=limits+[u-t-l,u-2*t+s,v-t-j,v-2*t,z-u,z-v,
                         u-3*l-6*p-4*s,v-3*j-3*p-2*s,z-l-j-3*p-2*s]
            rows=[row(c) for c in cons if c!=0]
            for basis in combinations(rows,4):
                cols=list(zip(*basis))
                den=det4(cols[:4])
                if not den:continue
                nums=[det4(cols[:i]+[cols[4]]+cols[i+1:4]) for i in range(4)]
                if all((sum(r[i]*nums[i] for i in range(4))-r[4]*den)*den<=0 for r in rows):
                    bounds.append(Fraction(nums[0]+nums[1],den))
assert min(bounds)==Fraction(1,48)
print("Exact vertex minimum outside the marked jump:",min(bounds))
