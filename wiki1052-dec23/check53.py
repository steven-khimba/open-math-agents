"""Finite controls for the positive series and the two-parameter charge."""
from fractions import Fraction as F
from math import comb, log2, prod
from itertools import product
from pathlib import Path
if not __debug__: raise RuntimeError("Enable assertions")
note=Path("Gims53.md").read_text()
block=note.split("```python\n")[1].split("```")[0]
assert 'import' not in block
exec(block)
print('Two-side minimum',answer)
count=0
for C in [2,6,14]:
    for qs in [(7,11),(3,5,17),(31,47),(59,),()]:
        for states in product(range(3),repeat=len(qs)):
            # 0 frozen, 1 absorbed alone, 2 retained
            X=C*prod(qs)-1
            c=C*prod(q for q,state in zip(qs,states) if state==0)
            exact=F(X+1,X)*prod(F(q+1,q) for q,state in zip(qs,states) if state==2)
            total=0
            for v in range(10):
                value=F(1,c**v)
                for q,state in zip(qs,states):
                    if state==0:continue
                    k=v+(state==2)
                    value*=F(1,(q+1)**v)
                    if k:
                        value*=sum(F(comb(k+h-1,h),(q+1)**h) for h in range(25))
                total+=value
            assert 0<exact-total<F(1,100)
            count+=1
print(count,'truncated positive expansions')
def psi(x):
    return -log2(1-2**(-x)) if x>=0.1 else -log2(-__import__('math').expm1(-x*__import__('math').log(2)))
worst=0
for delta in range(301):
    score=0
    for j in range(13):
        w=2**j
        if delta>8*w:continue
        score+=sum(min(w*2.**(-i),psi(w*2.**(-i-delta)))/w for i in range(1,100))
    worst=max(worst,score)
print('Sample maximum edge charge',worst)
