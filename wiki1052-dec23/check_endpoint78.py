"""Exact polynomial and height checks for Endpoint78, independent of limit arguments."""
from sympy import symbols, expand, cancel, invert, rem, Rational as F
Y,i,m,B,T,T1,zeta,alpha,beta=symbols('Y i m B T T1 zeta alpha beta')
W=(m*zeta*Y-B)/i
L=(T1*zeta*Y-i*T)/B
V=expand(W*L)
G=alpha*V+beta
assert cancel(V.subs(Y,0)-T)==0
for Z in (B/(m*zeta),i*T/(T1*zeta)):
    assert cancel(G.subs(Y,0)-G.subs(Y,Z)-alpha*T)==0
print("Both assignments give the same nonzero difference alpha*T")
count=0
for a in (1,2,3):
    for b in (-4,-1,0,1,3):
        F2=G.subs({i:3,m:8,zeta:F(1,5),B:7,T:5,T1:9,alpha:a,beta:b})
        for M in (W,L):
            M=M.subs({i:3,m:8,zeta:F(1,5),B:7,T:5,T1:9})
            if b==0 or 5*a+b==0:
                continue
            inv=invert(M*Y,F2,Y)
            assert rem(inv*M*Y-1,F2,Y)==0
            assert inv.coeff(Y,1)!=0
            count+=1
print(count,"quadratic inverses have nonzero linear term")
s,x,w,h,j,t,f=symbols('s x w h j t f')
assert expand((f-j-h-w-t)-((f-2*s)+(s-w-j)+(s-x-w-t)+(x+w-h)))==0
assert expand(2*s-(2*j+h-x)-(2*(s-w-j)+x+2*w-h))==0
assert 3+1+1-(1+4)==0
print("Common truncation margins and endpoint numerator height passed")
a,b,c,D,C=symbols('a b c D C')
H=a*D*Y+b*D-a*C
assert expand((D*Y+C)*H-D**2*(a*Y**2+b*Y+c))==b*D*C-a*C**2-c*D**2
gnum=max(2+3+4+3,2+5+4+4,5+4+3)
gden=3+4+3
fnum=1+2+2+1
fden=2+2
lin=gnum+fnum
adj=gnum+lin
const=lin+adj
rhs=gnum+fden+2+adj+1
assert (gnum,gden,fnum,fden,lin,adj,const,rhs)==(15,10,6,4,21,36,57,58)
assert 1+F(rhs,60)<2 and F(adj,60)<1 and 1+const<60
print("Quadratic elimination and both strict size bounds at denominator 60 passed")
