"""Finite tests of local implications. No asymptotic conclusion is inferred."""
from math import gcd, prod, log, atanh, exp, sqrt
from itertools import combinations, islice
from sympy import primerange, n_order, Matrix

def valuation(x, p):
    h = 0
    while x%p==0:
        h+=1
        x//=p
    return h

singles=pairs=0
for r in [3,5,7,11,13,17,19]:
    rows=[]
    for q in primerange(3,80000):
        h=valuation(q+1,r)
        if not h: continue
        m=(q+1)//r**h
        order=int(n_order(r,q))
        if order%2: continue
        d=order//2
        i,j=divmod(d,h)
        assert (pow(m,i,q)+pow(r,j,q))%q==0
        assert q-r**j>=r**h and h*h*log(r)<=d*log(m)
        singles+=1
        if d<2000: rows.append((h,m,d))
    for (h,m,d),(k,w,t) in combinations(sorted(rows),2):
        g=gcd(d,t)
        if d//g%2==0 or t//g%2==0: continue
        assert (w*r**(k-h)-m)%g==0
        if max(m,w)<g:
            assert w*r**(k-h)>=g
            pairs+=1
print('Single-prime floor inequalities:',singles,'nontrivial cross-prime spacing checks:',pairs)
c=sqrt(1-exp(-2))
steps=100000
area=0
for i in range(steps):
    u=c*(i+.5)/steps
    area+=c*(c*u-u*u)/(1-u*u)/steps
assert abs(c-area-(atanh(c)-c))<1e-9
print('Integral coefficient:',atanh(c)-c)
counts=[0,0,0]
for r in [5,13,17]:
    groups={}
    for q in primerange(3,5000):
        if (q*q+1)%r: continue
        order=int(n_order(2,q))
        if order%2 or order>1800: continue
        groups.setdefault(q%r,[]).append((q,order,valuation(q*q+1,r)))
    for group in groups.values():
        for D in (1,2,3):
            for rows in islice(combinations(group,2*D+1),8):
                mat=Matrix([[q**i*2**(order*j) for i in range(1,D+1) for j in (0,1)]+[2**order-1] for q,order,h in rows])
                det=abs(int(mat.det()))
                divisor=prod(q for q,o,h in rows)*2**(D*min(o for q,o,h in rows))*r**(D**2*min(h for q,o,h in rows))
                assert det%divisor==0
                counts[D-1]+=bool(det)
assert all(counts)
print('Nonzero square-seed determinants with all three factors, sizes 3, 5, 7:',counts)
