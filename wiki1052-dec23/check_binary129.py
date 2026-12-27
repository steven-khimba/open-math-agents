"""Implications only. The physical cuts and separation hypotheses need review."""
from z3 import And, Or, If, Reals, Solver, sat, unsat
p,s,w,q,d,k,l,j,f,g,u,e,h=Reals("p s w q d k l j f g u e h")
base=[v>=0 for v in (p,s,w,q,d,k,l,j,u)]+[p+s+w+q==e,e==1+h,h>0,3*h<1,
    k<=If(q>d,q,d), w+q>0]
def prove(label,hyp,goal):
    test=Solver()
    test.add(*base,*hyp)
    assert test.check()==sat,label
    test.add(~goal)
    assert test.check()==unsat,label
    print(label)
z=s+w+q
norm=[d<=2,8-e<=3*p+4*w+q+If(3*k>4*z,3*k,4*z)]
prove('Residual long alternatives',norm+[Or(p>=1,s>=1)],
      And(d>=k,9*k>7,4*w+2*q<2))
place=[f>=4,l+j+d+f<=8]
prove('Later long group fails E',norm+[s>=1],3*p+3*s+7*w+4*q<4+d)
prove('Later long group forces unit truncation',norm+place+[s>=1,f<=l+p+k],
      And(l>1,j+p+w<1,k-j-f<=-l,l<8-e+p))
pre=norm+[p>=1]+place
early=pre+[f<=j+p+w]
prove('Earlier return long placement needs short drop',early,j>2)
early += [g>=2,g<=l+p+w+k]
prove('Earlier return cut bounds',early,
      And(l+d<=1+h,j<=3+h,f+g-6<=2*h,8-j-4<2,l<1,
          8-l-d-j-4<1,l+f<8-e+p,l+k+f<8,
          j+w+p-f<1,l+j-3+p+w-1<1,p+w+3-f<1))
pre += [f<=l+p+k]
prove('Combined mass forces a long drop',pre,
      And(l+d>2,j<=p,l+j+2*e+p<8-e+p,k-j-f>p-8+e))
prove('Double truncation comparison',pre+[g>=2,u+g<=l],
      And(k-j-f<=-u-g,u+g<8-e+p))
pre += [j+p+w>=2,l>=2]
prove('Locations and small bounds',pre,
      And(3*j>2,l<3,8-l-d<6,8-l-d-j-f<1,8-l-d-j-4+l-2<1,
          l+p+k-f<1,l+j-3+p-1<1,p+k+3-f-j<1))
rest=[Or(w>=1,q>=1)]
C=2*e+p
prove('Product separation',rest,4+C<8-e+p)
cut=rest+[f>=4,l+j+d+f<=8]
prove('Full short error negligible',cut,k-8 < -l-j-C)
short=cut+[f<=l+p+k]
prove('Long jump impossible by separation',short+[g>=2,u+g<=l],
      And(j+p+w<g,u+p+w+k<f,u+j+p+w<8-e))
short += [l<=2,8<=2*l+3*e-2*w-q+k]
prove('Short placement forces a long unit jump',short,
      And(k>q,q>=1,l>1,j<=p))
prove('Unit jump gives contradiction',short+[g>=1,u+g<=l],
      And(k-j-f<=-u-g,j+p+w<g,u+j+p+w<8-e))
long=cut+[f<=j+p+w]
prove('Short jump required',long,j>2)
long += [g>=2,u+g<=j]
prove('Short error dominates or ties',long,k-u-g>=-l-f)
prove('Surviving ranges',long+[g<=l+p+w+k],
      And(w>=1,l+k>=1-h,l+d>=1-2*h,l+d<=1+h,k<=1+h,
          j>=3-h,j<=3+2*h,f<=4+2*h,g<=2+2*h))

a,b,r,v,U,Z=Reals("a b r v U Z")
phys=long+[g<=l+p+w+k,a==f-4,b>=0,b<=g-2,r==8-f-l-d-j,
           Z==j-3,U>=0,v>=0,v<=w-1]
prove('Physical locations',phys,And(l+d>=1-h,Z<=h,a+r<=2*h,
      a+b<1,r<1,l+k+f<8,l+f<8-e))
prove('Outside sign contradicts size',phys+[U+Z<=b],
      r+p+w-1<1)
prove('Short sign contradicts size',phys+[U+b<=Z],
      r+Z+p+w-1<1)


from sympy import symbols, expand
F,X,my,a1,M,m,t,T,Ry,I,Rp,Pt,y,Rpre,R1,P0,Q,J0,K,S=symbols(
    'F X my a1 M m t T Ry I Rp Pt y Rpre R1 P0 Q J0 K S')
alpha=X*my*a1
Rt=X*Ry+y*Rpre
R0=F*Rt+Rp*Pt
D=alpha*P0*Q*I*J0+X*my*P0*Q*I*t*R1+alpha*t*M*m*R0-t**2*Rt
E=D*S-t*(alpha*P0*K+T*Rt)*m*I
assert expand((E+t*T*Ry*I*X*m-t*Rt*(F*alpha*M*m-t)*S).subs(
    {P0:0,Pt:0,y:0}))==0
print("Retained offset reduction passed")
# Set even factors to zero and odd to one over F2.
assert int(E.subs({my:0,a1:0,m:0,t:1,X:1,Ry:1,y:0,Rpre:0,S:1}))%2==1
from sympy import Poly
assert Poly(E.subs({my:0,a1:0,m:0,t:1,S:1})-Rt,*[X,Ry,y,Rpre],modulus=2).is_zero
print("Odd error given odd retained offset passed")
