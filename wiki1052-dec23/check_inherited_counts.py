from collections import Counter
import json
from math import prod
rows=json.load(open('inherited_roots.json'))
bad=[(d,p) for d,p,f,t in rows if t=='excluded' and p not in (3,5,11,181)]
assert len(bad)==648
def count(a):
    return sum(a%d==0 and a//d%2==1 for d,p in bad)
for a in [60,90,105,126,180,210,225,231,240,250]:
    print('a',a,'lower bound',count(a))
for v in range(8):
    a=2**v*prod(range(1,251,2))
    print('2-adic class',v,'compatible exclusions',count(a))
for a in range(1,251):
    for k in range(1,16,2):
        assert count(a*k)>=count(a)
print('Odd-multiple comparisons',250*8)
