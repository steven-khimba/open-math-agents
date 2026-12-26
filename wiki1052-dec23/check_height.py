"""Finite controls for Height.md. The powers here are the exact factorisations."""
from math import log, log2, prod
from fractions import Fraction
from itertools import product

known = [{2:1,3:1}, {2:2,3:1,5:1}, {2:1,3:2,5:1},
         {2:6,3:1,5:1,7:1,13:1},
         {2:18,3:1,5:4,7:1,11:1,13:1,19:1,37:1,79:1,109:1,157:1,313:1}]
for e in known:
    a = e[2]
    n = prod(p**k for p,k in e.items())
    assert prod(p**k+1 for p,k in e.items()) == 2*n
    rows = sorted(p**k for p,k in e.items() if p != 2)
    A,B = 2**a+1, 2**(a+1)
    for i,x in enumerate(rows):
        assert A < B and (B-A)*x <= len(rows)*B
        assert Fraction(A,B) == prod(Fraction(t,t+1) for t in rows[i:])
        A *= x+1
        B *= x
    assert A == B
    print(n, len(rows), 'sorted cuts OK')

# Arbitrary synthetic entry counts. Take maximal jumps in the majorant
# V_{i+1}=(1+eta+k_i)V_i and pay all newly appearing logs at the current V_i.
# These exercise late counting with nonempty intervals, unlike the five examples.
count=0
for ks in product(range(4), repeat=6):
    m = sum(ks)
    if m == 0: continue
    for eta in [Fraction(1,100),Fraction(1,4)]:
        V = Fraction(1)
        entries=[]
        for k in ks:
            entries += [V]*k
            V *= 1+eta+k
        for B in set(entries+[Fraction(1),V]):
            r=sum(x>B for x in entries)
            # If first crossing is due to the eta term, keep it in the budget.
            assert V <= (m+1)*B*(1+eta)**len(ks)*2**r
            count += 1
print(count,'synthetic scale checks passed')
