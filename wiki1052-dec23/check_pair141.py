"""Implications only. The physical cuts and separation hypotheses need review."""
from z3 import And, Or, If, Reals, Solver, sat, unsat
p,s,w,q,d,k,l,j,f,g,u,e,h=Reals("p s w q d k l j f g u e h")
base=[v>=0 for v in (p,s,w,q,d,k,l,j,u)]+[p+s+w+q==e,e==1+h,h>0,27*h<11,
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
place=[f>=4,l+j+d+f<=8]
prove('Short comparison dominates by improved F',
      place+[8<=2*l+3*e-2*w-q+k],j+f-k<8-e+p)
prove('Long truncation separation',place,
      And(l+j+p+w<8-e+p,l+j+p+w+k<8))
prove('Later group short placement',place+[s>=1,d<=2,f<=l+p+k],
      And(l>1,j+p+w<1,l-1+p+w+k<4,l<8-e+p))
pre=norm+[p>=1]+place
prove('Earlier return norm',pre,And(k<=d,d>h))
early=pre+[f<=j+p+w]
prove('Earlier return long placement needs short drop',early,j>2)
early += [g>=2,g<=l+p+w+k]
prove('Earlier return cut bounds',early,
      And(l+d<=1+h,j<=3+h,f+g-6<=2*h,8-j-4<2,l<1,
          8-l-d-j-4<1,l+f<8-e+p,l+k+f<8,
          j+w+p-f<1,l+j-3+p+w-1<1,p+w+3-f<1))
pre += [f<=l+p+k]
prove('Combined mass forces a long drop',pre,
      And(l+d>2,j<=p,k-j-f>p-8+e))
prove('Double truncation comparison',pre+[g>=2,u+g<=l],
      And(k-j-f<=-u-g,u+g<8-e+p))
pre += [j+p+w>=2,l>=2]
prove('Locations and small bounds',pre,
      And(j>=1-h,l<3,8-l-d<6,8-l-d-j-f<1,8-l-d-j-4+l-2<1,
          l+p+k-f<1,l+j-3+p-1<1))
prove('Earlier return with common unit departure',pre+[4*w+2*q>=1],p+k+3-f-j<1)
rest=[Or(w>=1,q>=1)]
C=2*e+p

cut=rest+[f>=4,l+j+d+f<=8]

short=cut+[f<=l+p+k]
prove('Long jump impossible by separation',short+[g>=2,u+g<=l],
      And(j+p+w<g,u+p+w+k<f,u+j+p+w<8-e))
short += [l<=2,8<=2*l+3*e-2*w-q+k]
prove('Short placement forces k above q',short,And(k>q,j<=p))
prove('Common input forces half jump',short+[q>=1,l<=1],2*l>1)
prove('Unique equality placement',short+[w>=1,3*h<=1],
      And(3*h==1,w==1,q==0,l==2,d==2,k==2,j==0,f==4))
prove('Short placement stability',short+[w>=1],
      And(l>=3-3*h,j+2*(w-1)+q<=3*h-1))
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
      a+b<=2*h,r<1,l+k+f<8,l+f<8-e))
prove('Outside sign contradicts size',phys+[l+d>=1],
      r+p+w-1<1)
prove('Short sign contradicts size',phys+[U+b<=Z],
      r+Z+p+w-1<1)



case=short+[w>=1,g>=1,u+g<=l,v>=0,v<=w-1]
prove('Long jump exists and all long jumps lie below two',short+[w>=1],
      And(l>1,j+p+w<2))
prove('Truncation and error bounds',case,And(k-j-f<=-u-g,u+g<8-e+p,
      j+p+w-g<1+v,j+p+w<2))
from sympy import symbols, expand
A,F,P0,Q,I,J,t,a1,R1,M,m,Rt,R0,K,T,mt,S0,P=symbols('A F P0 Q I J t a1 R1 M m Rt R0 K T mt S0 P')
D=A*P0*Q*I*(J+t*R1/a1)+A*t*M*m*R0-t*t*Rt
E=D*S0-t*(A*P0*K+T*Rt)*mt*I
rho=R0-F*Rt
res=F*E-t*t*rho*S0
assert expand(res-I*(F*A*P0*Q*(J+t*R1/a1)*S0-F*t*(A*P0*K+T*Rt)*mt)-t*R0*S0*(F*A*M*m-t))==0
print('Exact residue before physical matching')

x=Reals('x')[0]
matched=case+[x>=0,1+x<=g,g<=j+p+w,l-1-x<=8*v+w-1]
err=j+p+w-g
tail=j+w-1-v
num=2-l+u
size=l-u-1-x
pos=2*l+3*p+3*s+w+2*q+k-8
survive=matched+[err>=2*v]
prove('Prefix square forces a positive earlier mass',survive,
      And(pos<l-u,g>3*p+2*s+q))
survive += [l-u<=3*p+2*s+q+2*(l-u-g)]
prove('Long error dominates',survive,And(u+g<l,k-j-f<-u-g))
common_case=short+[q>=1,l<=1,2*(j+p+w)>=1]
prove('Common case needs a second jump',common_case,
      And(l+d>2,l+d-4*w-2*q>1,d<3.05))
two=common_case+[d>=3]
prove('Physical slack and multiplier bounds',two,
      And(d<=3.04,w*30<1,q<1.05,4*w+2*q<2.2,
          8-l-d-j-4<0.05,l+j>0.95,j<1, d+l+j>3.95))
prove('First and second prefix quotient bounds',two,
      And(4*w+2*q-2<0.2,4*w+q-1<0.2))
D0=p+2*s+q
opposite=survive+[num<=err,Or(size<=pos+2*tail,size<=D0+2*(err-num))]
prove('Whole departure inequality',opposite,
      And(num+pos+2*tail-size<1,num+D0+2*(err-num)-size<1,D0+2*err-v+x<1))
# Exact identities for the two successive common prefixes and the lifted square.
Mone,Mtwo,Hone,Htwo,La,offset,first,term=symbols('Mone Mtwo Hone Htwo La offset first term')
assert expand(Mtwo*Htwo*first+term*offset-Hone*(first+Mone*offset)
    -first*(Mtwo*Htwo-Hone-La*offset)-offset*(term+La*first-Mone*Hone))==0
print("Common prefix identity")
an,nn,hh,dd,co,lam,bb,zz,rr,cc,bc,ct,ee,tt,ww,jj=symbols('an nn hh dd co lam bb zz rr cc bc ct ee tt ww jj')
lift=an*nn*hh+dd*co*lam*bb*(2*an*nn*zz+lam*an*bb*nn*rr)
final=an*nn*hh+dd*co*lam*bb*cc*(2*an*cc*bc*tt*ee+lam*(an*ct+bc*bb))
assert expand(lift-final-dd*co*lam*bb*(2*an*(nn*zz-cc*(cc*bc*tt*ee+lam*ct))
     +lam*(an*bb*nn*rr-cc*(bc*jj*ww+bc*bb-an*ct))+lam*cc*bc*jj*ww))==0
print("Exact positive lift to the departure modulus")
z=w-1
eta=3*h-1
prove('Written lift bounds',survive+[num<=err],And(
 err<=h-1+eta-z+8*v,
 num+pos+2*tail-size<=2*h-2+11*eta/2,
 D0+2*err-num-size<=5*h-3+8*eta,
 D0+2*err-v+x<=3*h-1+7*eta/2,
 2*h-2+11*eta/2<1,5*h-3+8*eta<1,3*h-1+7*eta/2<1))
mm=Reals("mm")[0]
prove('Larger common jump cannot come second',two+[mm>=1],
      mm+2>4*w+q+If(mm>=q,mm,q))
