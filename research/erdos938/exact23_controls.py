"""Regression cases for the two-variable cutoff and the open boundaries."""
from math import isqrt
import subprocess,sys,re
def run(x):
    output=subprocess.check_output([sys.argv[1],str(x)],text=True)
    found=[tuple(map(int,t)) for t in re.findall(r'inside a=(\d+) b=(\d+) q=(\d+)',output)]
    assert len(set(found))==len(found)
    assert all((x-2)**2<q<x*x-2 and q==a*a*b**3 for a,b,q in found)
    return set(found)
for x in range(4,201):
    expected={(a,b,a*a*b**3) for b in range(1,x) for a in range(1,x)
              if (x-2)**2<a*a*b**3<x*x-2}
    assert run(x)==expected,x
print('197 small intervals agree with the full Cartesian product')
for x,cores in [(11427,{2,3,5,17}),(2984191388685,{10,19,366,506})]:
    interior=run(x)
    canonical={b for a,b,q in interior if q!=(x-1)**2 and all(b%(j*j) for j in range(2,isqrt(b)+1))}
    assert canonical==cores
    assert len({q for a,b,q in interior})==5
    print(x,'unwanted squarefree cores',sorted(canonical))
