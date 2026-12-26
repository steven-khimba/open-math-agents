"""Exact bounds for RunThreshold.md and a finite check on the forest accounting."""
from fractions import Fraction as F
from itertools import product
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")

c,b,s=F(53949,100000),F(36937,100000),F(1927,1000)
def lower_power(t):
    assert t>1
    z=(t-1)/(t+1)
    x=2*(1-b)*sum(z**j/j for j in range(1,35,2))
    return sum(x**j/factorial(j) for j in range(16))
C=lower_power(2*s)+lower_power(s)-2*s*(1-b)-2*b
# The integrated error factor is at most 1 + (s-1) since v^(-b) <= 1 on [1,s].
assert 64*b>23 and 1<s<2
margin=c*C-b-2*c*s/2**23
assert margin>F(1,10**6)
print("exponent",float(b),"coefficient lower bound",float(C),"net margin lower bound",float(margin))

# At each T, the worst unary weight with zero exceptions is min(h,k,sT).
# Check the resulting forest inequality as well as persistence when raising T.
count=0
for n in range(1,6):
    for par in product(*(range(-1,j) for j in range(n))):
        for heights in product((1,2,4,8),repeat=n):
            def children(t):
                d={i:[] for i in range(n) if heights[i]>=t}
                for i in d:
                    j=par[i]
                    while j!=-1 and j not in d:
                        j=par[j]
                    if j!=-1:
                        d[j].append(i)
                return d
            cuts=[None]+[children(t) for t in range(1,9)]
            for t in (1,2,3,4,5,8):
                S=1927*t
                bill=cost=0
                for i,below in cuts[t].items():
                    h=1000*heights[i]
                    bill+=min(S,h-S)-max(S-h,0)
                    if not below:
                        cost+=h
                    if len(below)==1:
                        j=below[0]
                        cost+=min(h,1000*heights[j],S)
                        for u in range(t,min(heights[i],heights[j])+1):
                            assert cuts[u][i]==[j]
                assert bill<=cost
                count+=1
print("forest and threshold cases",count)
