from math import prod
from itertools import combinations
from sympy import primerange, isprime, perfect_power
import re
from pathlib import Path
def pp(n):
    w=perfect_power(n)
    return isprime(n) or (w and isprime(w[0]))
cases=0
for p in primerange(101,10000):
    for e in range(2,13):
        y=p**e
        x=y
        while x%2:
            cases+=1
            if (x+1)%p**(e-1)==0:
                assert x==2*p-1
            if x<=2*p-1 and pp(2*p-1):
                z=x
                bases=set()
                while z<=y and pp(z):
                    w=perfect_power(z)
                    base=w[0] if w else z
                    if base in bases:break
                    bases.add(base)
                    z=2*z-1
                assert z<=y
            x=(x+1)//2
print(cases,'odd chain positions through p<10000 and e<=12')
count=0
for k in range(2,6):
    for js in combinations(primerange(3,80),k):
        Y=prod(js)
        V=prod(y-1 for y in js)
        assert Y>Y-V>Y//min(js) and Y%(Y-V)
        count+=1
print(count,'multiple-expiry singleton exclusions')
exec('\n'.join(re.findall(r'```python\n(.*?)```',Path('Weighted32.md').read_text(),re.S)))
