"""Uniform dyadic counting by repeated one-bit splitting of both arms."""
from functools import lru_cache
from itertools import combinations
@lru_cache(None)
def possible(x):
    return all(pow(a,x-1,x)==1 for a in range(2,min(12,x)))
def intervals(bits):
    # Reciprocal abundance times 2^bits in [x-1,x].
    for e in range(3,bits+1):
        p=2**e-1
        if not possible(p):continue
        row=[p]
        for j in range(e,bits):
            row=[y for x in row for y in (2*x,2*x-1) if not y%2 or possible(y)]
        yield row
    # All later terminals together need one cell; allow two.
    yield [2**bits]
    yield [2**bits]
for k in (24,32,40,48,56,64):
    arms=list(intervals(k))
    print(k,list(map(len,arms)),sum(len(a)*len(b) for a,b in combinations(arms,2)),flush=True)
def audit(k,b):
    # Test every mantissa x/2^b between 1 and 2, regardless of primality.
    arms=list(intervals(k))
    print('depth',k,'grid bits',b,'widths',list(map(len,arms)),flush=True)
    for num,den in [(4,3),(8,5)]:
        T=num<<(2*k+b)
        count=0;bad=set()
        for u,v in combinations(arms,2):
            for x in u:
                for y in v:
                    count+=1
                    m=den*x*y
                    low=(T+m-1)//m
                    high=min((2<<b)-1,T//(den*(x-1)*(y-1)))
                    if low<=high:bad.update(range(low,high+1))
        print(num,den,'pairs',count,'possible grid points',len(bad),sorted(bad)[:5],flush=True)
for k,b in [(64,40),(96,64),(128,96),(160,128),(192,160)]:
    audit(k,b)
