"""Linear feasibility checks over exact rationals for the two cut arguments."""
from z3 import Reals, Solver, If, unsat, sat
p,s,w,q,d,k,l,j,f,g,u,e=Reals("p s w q d k l j f g u e")
base=[v>=0 for v in (p,s,w,q,d,k,l,j,u)]+[p+s+w+q==e,e<=1,w+q>0,
     k<=If(q>d,q,d),l+j+d+f<=8,f>=4]
def prove(label,hyp,goal):
    test=Solver()
    test.add(*base,*hyp)
    assert test.check()==sat
    test.add(~goal)
    assert test.check()==unsat,label
    print(label)
from z3 import And
prove('Long first error dominates',[],k-8 < -l-j-2*e-p)
long=[f<=j+p+w,g>=2,u+g<=j]
prove('Short tail dominates or ties',long,k-u-g>=-l-f)
prove('Long placement equality',long+[g<=l+p+w+k],
      And(e==1,p+w==1,q+s==0,l+d==1,k==d,j==3,f==4,g==2))
short=[f<=l+p+k]
prove('Long truncation separation',short+[g>=2,u+g<=l],
      And(j+p+w<g,u+p+w+k<f,u+j+p+w<7))
short += [l<=2,8<=2*l+3*e-2*w-q+k]
prove('Common jump forced',short,And(k>1,d>=k,l>1))
short += [4*w+2*q>=2]
prove('Short placement equality',short,And(e==1,l==2,j==0,k==2,d==2,2*w+q==1,f==4))
prove('First long unit jump',short+[g>=1,g<=p+w],And(g==1,p+w==1,q+s==0,p==w))
