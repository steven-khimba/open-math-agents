"""Implications only. The physical cuts and separation hypotheses need review."""
from z3 import And, Or, If, Reals, Solver, sat, unsat
p,s,w,q,d,k,l,j,f,g,u,e,h=Reals("p s w q d k l j f g u e h")
base=[v>=0 for v in (p,s,w,q,d,k,l,j,u)]+[p+s+w+q==e,e==1+h,h>0,12*h<1,
    k<=If(q>d,q,d), w+q>0]
def prove(label,hyp,goal):
    test=Solver()
    test.add(*base,*hyp)
    assert test.check()==sat,label
    test.add(~goal)
    assert test.check()==unsat,label
    print(label)
z=s+w+q
prove('Long residual groups excluded by norm',[Or(p>=1,s>=1),d<=8*h],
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
prove('Short placement contradicts cube',short,
      And(k>q,q>=1,j<=3*h,2*j+3*p+2*s+6*w+3*q<4))
long=cut+[f<=j+p+w]
prove('Short jump required',long,j>2)
long += [g>=2,u+g<=j]
prove('Short error dominates or ties',long,k-u-g>=-l-f)
prove('Surviving ranges',long+[g<=l+p+w+k],
      And(w>=1,l+k>=1-h,l+d>=1-2*h,l+d<=1+h,k<=1+h,
          j>=3-h,j<=3+2*h,f<=4+2*h,g<=2+2*h))
