from collections import defaultdict
from fractions import Fraction as F
from sympy import primerange
from math import log
checks=shared=0
primes=list(primerange(2,50000))
for ell in [3,5,7]:
    for j in [1,2]:
        D=ell**j
        payments=defaultdict(dict)
        for q in primerange(2,30):
            J=j
            while D*ell**(J+1-j) <= 140:
                J+=1
            base=q**D
            first={}
            charges=defaultdict(F)
            for i in range(j,J+1):
                weight=F(1) if i==J else F(ell-1,ell)
                for r in primes:
                    if (base+1)%r: continue
                    if r==2: continue
                    if (r-1)%D:
                        assert pow(q,ell**(i-1),r)==r-1
                        continue
                    first.setdefault(r,i)
                    charges[r]+=weight/ell**i
                base=base**ell if i<J else 0
            for r,i in first.items():
                assert charges[r]==F(1,ell**i)
                payments[r][q]=log(r)/(ell**i*log(q))
                checks+=1
        for r,rows in payments.items():
            shared+=len(rows)>1
            assert sum(v for v in rows.values() if v>2/D)<=1+9*D**(-.25)+8*D**(-.5)+2**(1-D)
print('Exact charges',checks,'shared columns',shared)
