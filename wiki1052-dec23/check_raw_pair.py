"""Small inverse-pair obstruction and finite checks for TwiceOdd.md."""
from math import gcd

def admissible(v):
    for q in (3, 5):
        used = { (v % (1 << j)) % q for j in range(8) if (v >> j) & 1 }
        if len(used) == q:
            return False
    return True

good = [v for v in range(3,256,4) if admissible(v)]
pairs = [(u,v) for u in good for v in good if u*v % 256 == 1 and u <= v]
print('admissible words', good)
print('inverse pairs', pairs)
assert pairs == [(63,191),(95,159),(127,127),(255,255)]
assert all(u%16 == v%16 == 15 for u,v in pairs)
for q in (3,5):
    survivors = [x for x in range(q) if all((x+2**j-1)%q for j in range(4))]
    print('four unit-run vertices modulo',q, survivors)
    assert survivors == [1]
for g,q in ((2,3),(3,5),(4,3)):
    assert (2 + 2**g)%q == 0
assert all((a+b)%16 for a in (1,3,5,9) for b in (1,3,5,9))

def signs(d):
    return [2**d+1+e*2**((d+1)//2) for e in (-1,1)]

for d in range(1,1000,2):
    u,v = signs(d)
    assert u*v == 4**d+1 and gcd(u,v) == 1
    assert (u%5==0) ^ (v%5==0)
    if d >= 7:
        assert min(u,v) > 2**(d-1)
        for k in (3,5,7,9):
            x,y = signs(k*d)
            assert all(z//gcd(z,u*v)>2**(d-2) for z in (x,y))
print('Signed factorisation checked at all odd d below 1000 and four extension ratios for d >= 7')
