"""Lower and upper rational certificates, using 2 atanh for logs."""
from fractions import Fraction as F

def logbounds(v, steps=8):
    assert v>=1
    z=(v-1)/(v+1)
    lo=sum(2*z**(2*i+1)/(2*i+1) for i in range(steps))
    return lo,lo+2*z**(2*steps+1)/((2*steps+1)*(1-z*z))

assert 2*F(51,10000)/F(49,100)**2 < F(44,1000)
assert 1+4*logbounds(F(10),80)[1] < F(10211,1000)
s=0
for j in range(1600,2009):
    alpha=max(F(1,2),F(1000,j))
    coef=F(456,1000)-2*logbounds(1/(2*(1-alpha)))[1]
    s+=max(0,coef)*logbounds(F(j+1,j))[0]
    if j in [1999,2008]:
        print(j+1,float(s),float(s/F(10211,1000)))
        if j==1999:
            assert s>F(45,1000)
            assert s/F(10211,1000)>F(1,230)
        else:
            assert s>F(47,1000)
            assert s/F(10211,1000)-logbounds(F(2009,2000))[1]>F(1,10000)
print('rational checks passed')
