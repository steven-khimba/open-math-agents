"""Finite exact audits of the raw-gcd and grouping steps, with no numerical logs."""
from fractions import Fraction
from itertools import combinations
from math import gcd,prod
from collections import Counter

counts=Counter()

def inspect(xs):
    k=len(xs)
    v=[2]
    u=[1]
    for x in xs:
        v.append(v[-1]*x)
        u.append(u[-1]*(x+1))
    e=[a-b for a,b in zip(v,u)]
    if min(e)<=0:return
    counts['sets']+=1
    for j,x in enumerate(xs):
        assert e[j]*x==u[j]+e[j+1]
        assert (e[j]+e[j+1])%gcd(u[j],x+1)==0
        assert e[j+1]%gcd(v[j],x+1)==0
        for y in xs[:j]:
            assert gcd(x+1,y+1)<=e[j]+e[j+1]
            counts['pairs']+=1
        counts['updates']+=1
    j=0
    while e[j]*v[k]>2*e[k]*v[j]:
        i=next(i for i in range(1,k-j+1) if xs[j+i-1]*e[j]<=2**(i+1)*v[j])
        assert v[j+i]<=v[j]**(i+1)*2**(i*(i+1))
        if i==1:
            assert e[j]*xs[j]<=4*v[j]
        else:
            assert (v[j+i]*256)**(4**i) <= (v[j]*256)**(7**i)
        counts['group '+str(i)]+=1
        j+=i
    assert v[k]<=2*e[k]*v[j]

for rows in [(3,7,11,13,19,37,79,109,157,313,625),
             (5,7,11,13,17,19,23,29,31,37,41,43),
             (3,5,7,11,13,17,19,23,29,31,37),
             (7,41,81)]:
    for m in range(1,len(rows)+1):
        for xs in combinations(rows,m):
            inspect(xs)
for i in range(2,100):
    assert (i+1)*4**i<=7**i
    assert (i*(i+1)+8)*4**i<=8*7**i
for L in range(3,256):
    eps=Fraction(1,256*L*2**L)
    assert (1-eps)*(2-eps)**(L-1)>=2**(L-2)
    assert Fraction(1,128*L)+Fraction(3,64*L*4)<Fraction(1,2*L)
print(dict(counts))
print('Checked group factors 2..99 and receiver constants L=3..255')
