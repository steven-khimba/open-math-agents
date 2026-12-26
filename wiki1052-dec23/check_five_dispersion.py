"""Finite controls for FiveDispersion.md. No primality assumptions beyond factorint."""
from collections import Counter
from math import prod
from sympy import factorint, n_order
stats=Counter()
def v5(x):
    t=0
    while x%5==0:
        t+=1
        x//=5
    return t
def H(x):
    z=x+1
    while z%2==0:z//=2
    return z//5**v5(z)
for d in range(5,130,2):
    D=factorint(d)
    if len(D)!=1:continue
    p,j=next(iter(D.items()))
    if p==3:continue
    F=(2**d+1)//(2**(d//p)+1)
    Q=factorint(F)
    assert prod(q**v for q,v in Q.items())==F
    assert all(n_order(2,q)==2*d for q in Q)
    x=min((q**v for q,v in Q.items()),key=lambda x:v5(x+1))
    assert 20*H(x)>=d
    stats['ordinary']+=1
    for q in Q:
        for e in range(3,10):
            assert H(q**e)*24>=q
            stats['higher']+=1
# Check the exceptional 3-power valuations without expanding 2^(3^j).
x=2
for j in range(2,10001):
    x=pow(x,3,5**12)
    z=x*x-x+1
    assert max(v5(z-3),v5(z+3))<=2+v5(j-1)
    stats['three_indices']+=1

for q in range(3,540,2):
    for k in range(2,160,2):
        r=k*q+1
        m=min(v5(q*q+1),v5(r*r+1))
        assert (r-q)%5**m==0 or (r+q)%5**m==0
        assert q*q<=4*r*H(q*q)*H(r*r)
        stats['common']+=m>0
        stats['collisions']+=1
# Actual lifts forming a path 5 -> 11 -> 683 in the binary exponent.
a=5*11*683
for d,q in [(5,11),(11,683)]:
    assert n_order(2,q)==2*d
    assert pow(2,a,q*q)==q*q-1 and pow(2,a,q**3)!=q**3-1
    stats['lift_edges']+=1
print(dict(stats))
