"""Implications only. The physical cuts and separation hypotheses need review."""
from z3 import And, Or, If, Reals, Solver, sat, unsat
p,s,w,q,d,k,l,j,f,g,u,e,h=Reals("p s w q d k l j f g u e h")
base=[v>=0 for v in (p,s,w,q,d,k,l,j,u)]+[p+s+w+q==e,e==1+h,h>0,5*h<1,
    k<=If(q>d,q,d), w+q>0]
def prove(label,hyp,goal):
    test=Solver()
    test.add(*base,*hyp)
    assert test.check()==sat,label
    test.add(~goal)
    assert test.check()==unsat,label
    print(label)
z=s+w+q
prove('Long residual groups excluded by norm',[Or(p>=1,s>=1),d<=1],
      3*p+4*w+q+If(3*k>4*z,3*k,4*z)<8-e)
rest=[Or(w>=1,q>=1)]
C=2*e+p
prove('Product separation',rest,4+C<8-e)
cut=rest+[f>=4,l+j+d+f<=8]
prove('Full short error negligible',cut,k-8 < -l-j-C)
short=cut+[f<=l+p+k]
prove('Long jump impossible by separation',short+[g>=2,u+g<=l],
      And(j+p+w<g,u+p+w+k<f,u+j+p+w<8-e))
short += [l<=2,8<=2*l+3*e-2*w-q+k]
prove('Short placement forces a long unit jump',short,
      And(k>q,q>=1,l>1,j<=3*h))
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
      r+2*b+p+w-1<1)
prove('Short sign contradicts size',phys+[U+b<=Z],
      r+b+Z+p+w-1<1)

from sympy import symbols, expand
M,m,t,alpha,P0,P1,R0,R1,L,R,aa=symbols('M m t alpha P0 P1 R0 R1 L R aa')
# R0 here is the prefix offset and R1 the retained offset.
# Modulo y replace L alpha M m by t.
expr=alpha*t*M*m*(L*R1+R0*P1)-t**2*R1
assert expand(expr-alpha*t*M*m*R0*P1-t*R1*(alpha*L*M*m-t))==0
print("Offset cancellation passed")
# The two height sums on each side after clearing. Use an upper
# bound on the short terminal offset, without assuming equality.
a,r,b,z,p,w,v,U=symbols('a r b z p w v U')
E=z+w-1+p-a
for num,den,target in [(b+(U+v)+(z-b-U),v,r+b+z+p+w-1+v),
                       (b+v,(U+v)+(b-U-z),r+2*b+p+w-1+v)]:
    assert expand(E+(a+r+b)+den-target)==0
    assert expand(r+p+(w-1-v)+b+num-target)==-v
print("Both cleared height sums passed")
H,Hs,Y,Ys,Z,Zs,T,K=symbols("H Hs Y Ys Z Zs T K")
transfer=(H-t**2*Y)*Z-t*(K+T*Y)
errors=(t**2*Z+t*T)*(Ys-Y)-(Hs-H)*Z-(Hs-t**2*Ys)*(Zs-Z)
assert expand(transfer-errors-((Hs-t**2*Ys)*Zs-t*(K+T*Ys)))==0
print("Transfer error signs passed")
