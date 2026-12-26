"""Exact controls for FibonacciCycles.md. Run with assertions enabled."""
from check_shared import explore
from check_whole import F, prod

if not __debug__:
    raise RuntimeError("Enable assertions")
fib = [0,1]
for _ in range(75):
    fib.append(sum(fib[-2:]))
for i in range(5,72,6):
    p,q = fib[i],fib[i+2]
    assert p*p+1 == q*fib[i-2] and q*q+1 == p*fib[i+4]
    assert fib[i-2]*fib[i+4]==p*q+3
for i,r in zip(range(17,71,6),(37,5,557,5,2789,13,953,353,5)):
    assert any(v>r and v%r==0 for v in (fib[i],fib[i+2]))
    print('excluded start',i,'by divisor',r)
tail=F(4,fib[71])+F(1,2**165)
assert tail < F(2,10**14)
assert F(3,10**12)-tail > F(298,10**14)
print('tail upper bound',tail)
assert 89**2+1==2*233*17 and 233**2+1==2*89*5*61
block = (25,169,17,9)
assert prod(F(x+1,x) for x in block)==F(16,13)
print('residual forest prefixes, largest cutoff',explore(13,skip=(3,5,9,13,17,25,169),G=F(3,2),exponent=1))
t=F(1,1000)
assert 6*F(14,13)*t/(1-t)<1-F(24,13)/F(32,17)
print('pair 5,13 deletion bound verified')
assert F(1,2**37+1)>F(298,10**14)
