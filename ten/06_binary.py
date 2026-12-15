"""Dyadic branch and bound independent of jump length, applied to all 27-bit transfers."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from pathlib import Path
from functools import lru_cache
@lru_cache(None)
def possible(x):
    return all(pow(a,x-1,x)==1 for a in range(2,min(12,x)))
# Keep every possible Mersenne terminal. All exponents >=64 use one static interval.
term=[(2**e-1,e) for e in range(3,64) if possible(2**e-1)]+[(0,64)]*2
print('terminals',term)
# At tick k an arm with terminal 2^e-1 has reciprocal abundance
# in [(x-1)/2^(k+e),x/2^(k+e)]. Large terminals have [1-2/2^64,1].
def check(a,b,t):
    left,e=a;right,f=b
    if not left:left=2**63;e=63
    if not right:right=2**63;f=63
    stack=[(left,e,right,f)]
    while stack:
        x,i,y,j=stack.pop()
        v=t.denominator<<(i+j)
        if (x-1)*(y-1)*t.numerator>v or x*y*t.numerator<v:continue
        if i>j:x,i,y,j=y,j,x,i
        if i>=63:return True
        stack.append((2*x,i+1,y,j))
        if possible(2*x-1):stack.append((2*x-1,i+1,y,j))
    return False
for branch,scale in [('odd',F(4,3)),('even',F(8,5))]:
    cover=[tuple(map(F,line.split())) for line in Path(__file__).with_name('06_windows_'+branch+'.txt').read_text().splitlines()]
    lo=2**26
    cand=[]
    for l,r in cover:
        for x in range(-(-l.numerator*lo//l.denominator),min(2*lo,1+int(r*lo))):
            q=x//(x&-x)
            if q>3 and all(q%d for d in range(3,isqrt(q)+1,2)):cand.append((q,F(x,lo)/scale))
    rem=[(q,a,b) for q,t in cand for a,b in combinations(term,2) if check(a,b,t)]
    print(branch,len(cand),'remaining',len(rem),rem[:20],flush=True)
