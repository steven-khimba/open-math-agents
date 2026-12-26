"""Finite checks for QuarterReturn.md. Run with Python and SymPy."""
from sympy import divisors, primerange, symbols, expand
from math import prod

def val(x,p):
    k=0
    while x%p==0:
        k+=1
        x//=p
    return k

pairs=set()
for start,block in [(2,[1,2,9,19,14,3]),(3,[1,3,14,19,9,2])]:
    x,y=1,start
    for i in range(120):
        assert x%24==block[i%6]
        assert x*x+y*y==5*(x*y-1)
        assert (x*y-1)*(x*(5*x-y)-1)==x**4+1
        pairs.update([(x,y),(y,x)])
        x,y=y,5*y-x
print('oriented adjacent pairs',len(pairs))
violations=set()
equal=set()
tests=returns=0
for b in primerange(3,1001):
    for e in range(1,21):
        if b**e>10**14: break
        for Q in divisors(b**e+1):
            if Q==1 or Q%2==0: continue
            tests+=1
            f=val(Q+1,b)
            if not f: continue
            returns+=1
            if e<4*f: violations.add((b,e,Q))
            if e==4*f:
                B=b**f
                assert (B,(Q+1)//B) in pairs
                equal.add((b,e,Q))
assert violations=={(3,2,5),(5,3,9),(5,7,449)}
print('odd divisors',tests,'returns',returns)
print('exceptions',sorted(violations))
print('equality',sorted(equal))
b,c,d,D,t=symbols('B c d D t')
assert expand((c*d-D*b)*b-d*d-c)==expand(-(d*d+D*b*b+c-c*b*d))
assert expand((d*t-D)*b-d**3-t - (d*(b*t-d*d-c) + (c*d-D*b-t)))==0
assert expand(t**3*((d*t-D)*b-d**3-t) - ((d*t-D)*(t**3*b-(d*t)**2-d*t*D-D**2)-(D**3+t**4)))==0
print('recurrence and divisibility identities verified')
