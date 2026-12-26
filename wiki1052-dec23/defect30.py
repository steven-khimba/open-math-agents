from fractions import Fraction
from sympy import factorint
c=1+Fraction(100000,53949)
lam=Fraction(13,4)
f=3
for i in range(101):
    assert f<lam**(i+1)
    if i==1:
        assert (lam-c)*f>2
    f=c*f+2
print("101 rational transition bounds and induction margin passed")
for n in (6,60,90,87360,146361946186458562560000):
    powers=factorint(n)
    a=powers[2]
    odd={p**e for p,e in powers.items() if p!=2}
    heads=[x for x in odd if (x+1)//2 not in odd]
    B=len(heads)+1
    K=sum(powers.values())-2*len(powers)+3
    assert B-1+sum(factorint(2**a+1).values())<=2*K
    N=D=total=1
    for x in sorted(heads+[2**a]):
        h=0
        y=x
        total*=x
        while x%2 and 2*y-1 in odd:
            h+=1
            y=2*y-1
            total*=y
        g=2*D-N
        assert 0<g<=D and (x+1)*g<4*B*D
        g1=2**h*(g*(x+1)-4*D)+2*D
        assert g1>=0 and (2**h<=2*D or g1>=2*D)
        N*=2**h*(x+1)
        D*=y
        assert 2*D-N==g1
    assert N==2*D and total==n
    print(n,"a",a,"b",B-1,"K",K,"exact final deficit",2*D-N)
count=0
for D in range(1,81):
    for g in range(1,D+1):
        for x in range(3,62,2):
            for h in range(1,14):
                if 2**h<=2*D: continue
                y=1+2**h*(x-1)
                gp=2*D*y-(2*D-g)*2**h*(x+1)
                assert gp<0 or gp>=2*D
                count+=1
print(count,'long transition gap checks passed')
