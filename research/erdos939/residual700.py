"""Close the three residual rows in interval700.log."""
import variable_cusp as V
import beyond as B
from math import isqrt,prod
from itertools import product
from ast import literal_eval
B.T.rank={}
last=open('interval700.log').read().splitlines()[-1]
assert literal_eval(last.split('unresolved ')[1])==[(629,(629,-1,1)),(681,(1,-3,227)),(689,(689,-1,1))]
assert B.split(629)
print('629 excluded')
q=907
assert all(q%i for i in range(2,isqrt(q)+1))
V.qs=V.qs[:20]+[q]
assert V.solve((1,-3,227),limit=q,bound={2:3,3:1,227:1})
print('681 excluded')
left=[]
for where in product(range(3),repeat=2):
    m,h,w=[prod(x for i,x in zip(where,[13,53]) if i==s) for s in range(3)]
    t=(4*h*h,-w,m*m)
    for o in (False,True):
        B.T.primes=[13,53]
        if B.T.viable(t,odd_roots=o) and not B.rankzero(t):
            left.append((t,o))
assert left==[((4,-689,1),False)]
print('689 requires Sophie Germain split',left)
