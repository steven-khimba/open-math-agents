"""Integer and rational checks for LatticeBudget.md. No primality claims for 2**i-1."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

indices = list(map(int, Path(__file__).with_name('gimps_below_84m.txt').read_text().split()))
assert indices == sorted(set(indices)) and len(indices) == 51 and indices[-1] == 82589933
assert all(not any(i % p == 0 for p in range(2, isqrt(i)+1)) for i in indices)
lo = 10**6
cut = Q(237, 100)
radius = Q(473, 200)
charged = Q(331, 100)
assert 21**5 < 2**22 and 97**5 < 2**33
assert radius**3 > 6*Q(11,5) == 4*Q(33,10)
assert charged**4 > 24*5
assert radius + Q(20,10000) < cut and charged + Q(20,30000) < Q(10,3)
assert 5/charged > 1+Q(5,16)+Q(2,31)
assert charged**4 * Q(5,16) / (31**3) < Q(1,5)**4
assert 2**2 * cut**3 < 8**2
assert Q(21,4)*10000+1 < Q(53,1000)*lo
assert 100/radius > 22
assert 4*1000 < radius*10000
print('Coefficient, volume and gap checks passed')

def start(i):
    return isqrt(((100*i)**3 - 1)//237**3) + 1

def fits(a,i):
    return (100*i)**3 <= 237**3*a*a

small = [i for i in indices if i <= 127]
assert len(small) == 12
cost = 0
for i in small:
    C = i+3
    f = isqrt(2*C)+1
    assert (f-Q(1,40))**2 > 2*C
    assert 4 <= f <= 17 and C*1000 > 22*f and i+3 <= 1000*f
    cost += f
assert cost == 105 and fits(lo,small[-1])
print('Small leaf coefficient sum',cost)

upper = start(84000000)-1
assert not fits(upper,84000000) and fits(upper+1,84000000)
points = sorted({lo}|{start(i) for i in indices if lo < start(i) <= upper})
for a in points:
    if a > lo:
        assert any(fits(a,i) and not fits(a-1,i) for i in indices)
    allowed = [i for i in indices if fits(a,i)]
    total = sum(i+3 for i in allowed)
    # x + total <= a/6
    assert a > 6*total and (100*(a-6*total))**3 >= (6*237)**3*a*a
    # 105 sqrt(a) + (M(x)-12)x <= 4a/9. Round the square root up.
    spare = 4*a - 9*cost*(isqrt(a-1)+1)
    assert spare > 0 and (100*spare)**3 >= (9*237*(len(allowed)-12))**3*a*a
print('Both bounds passed for',len(points),'intervals, inclusive endpoints',lo,upper)
print('First interval count',sum(fits(lo,i) for i in indices),'last',sum(fits(upper,i) for i in indices))
