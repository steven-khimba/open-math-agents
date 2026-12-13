"""Check the exact denominator formula, including the factor at two."""
from linked_two import *
def split(n):
    x=prod(p**(e//4) for p,e in primepowers(abs(n)))
    return n//x**4,x
def controls():
    count=0;roles=[0,0,0]
    for e in range(16,401,16):
        for u in range(1,301,2):
            if gcd(e,u)>1:continue
            for v in [e+u,e-u]:
                t,xyz=zip(*[split(k) for k in (e,v-e,-v)])
                for i,((a,b,c),(x,y,z)) in enumerate(zip(rotations(t),rotations(xyz))):
                    d=a*b*c*c
                    P=Fraction(-a*c*x*x,y*y),Fraction(-a*c*c*x*z*z,y**3)
                    assert P[1]**2==P[0]**3+d*P[0]
                    B=plus(P,P,d)
                    assert B[0]==Fraction(a*x**4-b*y**4,2*x*y*z*z)**2
                    assert B[0].denominator==((1 if z%2==0 else 2)*x*y*z*z)**2
                    if z%2 and z>1:roles[i]+=1
                count+=1
    print('primitive signed identities',count,'nontrivial odd isolated roots by rotation',roles)
if __name__=='__main__':controls()
