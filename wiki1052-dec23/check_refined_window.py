"""Directed rational rounding of the lower integrals in RefinedWindow.md."""
from fractions import Fraction as F
from math import isqrt

c=F(397,100)
a=4*c/17
assert c/a==F(17,4) and c>4-F(2,53)
N=6000
D=10**14
def floor_units(x):
    return int(x*D) if x>=0 else -int(-x*D)-1

def upper(theta):
    if theta<=F(8,15):
        return 48/(47-56*theta)
    if theta<=F(3,5):
        return 10/(9-10*theta)
    return 8/(3-theta)

# Each discontinuity of C lies at a mesh point, left limits for right sums.
v=[0]
for j in range(N//2+1,2*N//3+1):
    v.append(v[-1]+1+floor_units(upper(F(j,N))/N))

def log_upper(x):
    z=(x-1)/(x+1)
    return sum(2*z**(2*i+1)/(2*i+1) for i in range(10))+2*z**21/(21*(1-z*z))

for m,gap in [(2000,F(56,1000)),(2160,F(14,10000)),(2163,F(4,10000))]:
    b=F(m,1000)
    s=0
    for i in range(3*N//2,m*N//1000):
        l,r=F(i,N),F(i+1,N)
        R=1-1/l if l>=2 else F(1,2)-F(v[(N*N+i-1)//i-N//2],D)
        R=max(0,R-2*(1-a)**2/a-(1-a)*max(0,r-2)/2)
        root=F(isqrt(isqrt(floor_units((l/b)*D**3))),D)
        assert root**4<=l/b<(root+F(1,D))**4
        w=(1+c/a*(l/b)**5*root)/(c+a)
        s+=floor_units(R*w/(i+1))
    bound=F(s,D)-log_upper(b/2)
    print(float(b), 'certified lower bound rounded for display', float(bound))
    assert bound>gap
