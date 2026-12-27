"""Small proper divisors on the first two steps above a Mersenne prime."""
from uniform56 import indices,K
if not __debug__: raise RuntimeError("Enable assertions")
exps=indices+[K,24036583,25964951,30402457,32582657,37156667,42643801,
              43112609,57885161,74207281,77232917,82589933]
assert len(exps)==51 and sorted(set(exps))==exps
for i,s in enumerate(exps,1):
    if s in [132049,74207281]:
        print(i,s,"separate",flush=True)
        continue
    for d in [1120591,1874377,*range(3,10000,2)]:
        hit=False
        for j in (1,2):
            c=2**(j+1)-1
            if (pow(2,s+j,d)-c)%d==0 and (s>24 or 2**(s+j)-c>d):
                assert 1<d<2**24-7
                print(i,s,j,d)
                hit=True
                break
        if hit:break
    else: raise ValueError(s)
