from itertools import product
from math import comb, gcd
from collections import Counter
from sympy import symbols, Poly, Rational, binomial, integer_nthroot, Matrix
from functools import reduce
stats=Counter()
z=symbols('z')
# Curves at positive points in the physical region. Test positive simple zeros
# of the Laurent restriction by exact root isolation after clearing powers.
for b,d,r in product([0,1,3],[1,3],[1,3]):
    for u,v in product(range(-3,4),repeat=2):
        if gcd(u,v)!=1: continue
        F=((16*z**u-b)*(32*z**v-d)-r)*z**(max(0,-u)+max(0,-v))
        P=Poly(F.expand(),z)
        assert any(m==1 and lo>0 for (lo,hi),m in P.intervals(eps=Rational(1,10**7)))
        stats['line restrictions']+=1
# Exact small spectra and the dominant-pair covering of an integer grid.
for a,b,c,d in [(2,2,2,1),(2,2,0,-1),(6,2,0,-3),(12,4,6,1),(4,4,4,1)]:
    for i,j in product(range(2,31),repeat=2):
        P=(a<<(i+j))-(b<<i)-(c<<j)+d
        assert P+(b<<i)-d==((a<<i)-c)<<j
        for e in [2,3,5,7]:
            if integer_nthroot(P,e)[1]:stats['small perfect powers']+=1
        stats['expansions']+=1
for co in [{(0,0):1,(1,0):-1,(0,1):1,(2,2):-1},
           {(3,0):1,(0,2):-1},{(0,0):-3,(0,1):1,(1,0):1},
           {(0,0):3,(2,0):5,(1,1):-4,(0,1):-2}]:
    for x,y in product(range(25),repeat=2):
        terms=sorted([(abs(c)<<(i*x+j*y),c,i,j) for (i,j),c in co.items()],reverse=True)
        if sum(c<<(i*x+j*y) for _,c,i,j in terms):continue
        hi,lo=terms[:2]
        assert hi[0]<=(len(terms)-1)*lo[0]
        assert hi[2:]!=lo[2:]
        stats['dominant pairs']+=1
# Compare integer-scaled columns to binomial approximation with rational
# leading root. Use boxes at large exponents, no floating point.
for e in [2,3,5,7]:
    for i,j in product(range(500,510),range(650,660)):
        if (i+j)%e:continue
        X,Y=2**i,2**j
        P=X*Y-3*X-5*Y+11
        t=Rational(P-X*Y,X*Y)
        app=2**((i+j)//e)*sum(binomial(Rational(1,e),k)*t**k for k in range(9))
        assert app>1 and abs(app**e-P)<Rational(1,2**2200)
        stats['Taylor checks']+=1
print(dict(stats))
assert len(stats)==5 and min(stats.values())>0
