from fractions import Fraction as Q
from sympy import factorint
from math import log2
c=1+Q(100000,53949)
count=0
for e in range(1,151):
    for d in range(e+1 if e>1 else 1):
        for m in (0,1):
            if e==1:
                F=c+m
            else:
                F=1+Q(e-d if m else max(0,1-d),e-1)
            assert F>=1
            assert F**3*Q(3)**(d-m) <= (c**3 if e==1 else 3**(2*e-2))
            count+=1
print(count,'exact weighted inequalities',1/log2(float(c)*3**(2/3)))
for n in (6,60,90,87360,146361946186458562560000):
    powers=factorint(n)
    a=powers[2]
    odd={p**e:p for p,e in powers.items() if p!=2}
    heads=sorted([x for x in odd if (x+1)//2 not in odd]+[2**a])
    rows={}
    for x in heads:
        h=0
        y=x
        while x%2 and 2*y-1 in odd:
            h+=1
            y=2*y-1
        rows[x]=(y,h,odd.get(y,2))
    loc={p:x for x,(_,_,p) in rows.items()}
    K=sum(powers.values())-2*len(powers)+3
    r=sum(p!=2 and powers[p]>=2 for p in loc)
    assert len(heads)-1<=K-sum(factorint(2**a+1).values())+1+r
    R=Q(1)
    paid={}
    marks=ds=0
    for x,(y,h,p) in rows.items():
        prev=R
        R*=Q(2**h*(x+1),y)
        if p==2:continue
        d=paid.get(p,0)
        ds+=d
        fac=factorint(x+1)
        m=any(loc[l]>x for l in fac if l!=2)
        marks+=m
        assert prev.numerator%p**d==0
        assert R.denominator*p**d<=prev.denominator*y
        if not m:assert R.numerator*p**d<=prev.numerator*2**(h+fac[2])
        for l,v in fac.items():
            if l!=2:paid[l]=paid.get(l,0)+v
    assert R==2 and ds>=marks
    print(n,'marks',marks,'earlier copies',ds)
# Local cancellation stress test. Previous payments can include even-head
# copies, and the same odd prime may be paid again on the current step.
count=0
for p in (3,5,7,11):
    for e in range(1,10):
        for prior in range(e+1):
            for d in range(prior+1):
                for now in range(e-prior+1):
                    for h in range(5):
                        R=Q(p**prior,13**2)
                        T=R*Q(2**(h+1)*13*p**now,p**e)
                        assert T.numerator*p**d<=R.numerator*2**(h+1)
                        assert T.denominator*p**d<=R.denominator*p**e
                        count+=1
print(count,'local cancellation checks')
