from math import gcd,lcm
from collections import defaultdict
from sympy import primerange,n_order
S=(2,3,5,7)
classes=defaultdict(set)
edges=overlaps=0
for q in primerange(3,12000):
    for e in (1,2,3,4,5,6,9,10,15,21):
        D=1
        for ell in S:
            if pow(q,e,ell)!=ell-1: continue
            d=1 if ell==2 else n_order(q,ell)//2
            x=q**d+1 if ell!=2 or e%2 else 2
            while x%ell==0:
                x//=ell
                D*=ell
        for p in S:
            if q==p: continue
            r=n_order(p,q)
            if r%2 or r>120: continue
            assert pow(p,r//2,q)==q-1
            g=gcd(D,r)
            assert g in (1,2)
            overlaps+=g==2
            edges+=1
            classes[p,r,D,q%D].add(q)
pairs=0
for (_,r,D,_),values in classes.items():
    values=sorted(values)
    for x,y in zip(values,values[1:]):
        assert (y-x)%lcm(r,D)==0 and 2*(y-x)>=r*D
        pairs+=1
assert pairs and overlaps
print('Incidences',edges,'gcd two',overlaps,'consecutive spacings',pairs)
