"""Recompute all coefficients at d=577 via finite fields, and a coarse lower bound."""
from math import isqrt
from fractions import Fraction as F
import ast,subprocess
from excess import patterns
from twists import curves
import twists
K=23080
a=[0,1]
for n in range(2,K+1):
    p=next((k for k in range(2,isqrt(n)+1) if n%k==0),n)
    if n==p:
        if p in (2,577) or p%4==3:a.append(0)
        else:
            squares={x*x%p for x in range(1,p)}
            a.append(sum(0 if r==0 else -1 if r in squares else 1
                         for r in ((x**3+577*x)%p for x in range(p))))
    else:
        m=n//p
        a.append(a[p]*a[m]-(p*a[m//p] if m%p==0 and p not in (2,577) else 0))
gp=ast.literal_eval(subprocess.check_output(['gp','-fq'],text=True,
    input=f'print(ellan(ellinit([0,0,0,577,0]),{K}))\n'))
assert gp==a[1:]
print('matched',K,'coefficients')
# 3.14159 < pi < 3.14160, alternating Taylor through degrees 3 and 2
x=F(314159,230800000);y=F(314160,230800000)
S=10**14
l=int(S*(1-y+y*y/2-y**3/6));u=int(S*(1-x+x*x/2))+1
# Work backwards, allowing an adversarial tail sum_{j>=1} (K+j)t^j.
error=K*F(u,S-u)+F(S*u,(S-u)**2)
b=(-S*error)//1
for n in range(K,0,-1):
    b+=S*a[n]//n
    b=b*(l if b>0 else u)//S
print('independent lower bound',F(2*b,S))
assert 2*b>6*S
twists.primes=[577]
rows=[t for D,t in patterns(577) if D==577]
assert len(rows)==3
assert [t for t in rows if 577 not in curves(t)]==[(1,-577,1)]
print('D=577',[(t,curves(t)) for t in rows])
