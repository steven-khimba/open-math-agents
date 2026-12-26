from sympy import primerange, n_order
from itertools import combinations
from math import prod
hits = lifts = orders = 0
for q in primerange(3,300):
    for k in (1,2,4,8):
        roots=[]
        for r in primerange(3,200):
            if pow(q,k,r)!=r-1: continue
            assert n_order(q,r)==2*k
            hits+=1
            if pow(q,k,r*r)==r*r-1:
                lifts+=1
                continue
            roots.append(r)
            for u in (1,3,5,r,3*r,r*r):
                assert (pow(q,k*u,r*r)==r*r-1)==(u%r==0)
            assert sum(pow(q+i*r,k,r*r)==r*r-1 for i in range(r))==1
        e=k*prod(roots)
        for size in range(1,len(roots)+1):
            for subset in combinations(roots,size):
                d=prod(subset)
                assert e%(k*d)==0 and (e//(k*d))%2
                orders+=1
print(hits,'roots,',lifts,'square lifts,',orders,'nonempty subset checks')
