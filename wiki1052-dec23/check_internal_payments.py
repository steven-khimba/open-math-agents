"""Squared weights keep all checks integral."""
from math import prod
from sympy import factorint, primerange

if not __debug__:
    raise RuntimeError("Enable assertions")


def cost(x):
    return ((x+1) & -(x+1)).bit_length()-1


def output(x):
    return (x+1) >> cost(x)


for n in (6, 60, 90, 87360, 146361946186458562560000):
    exps = factorint(n)
    a = exps.pop(2)
    F = 2**a+1
    J = {q for q,e in exps.items() if cost(q**e)<=2}
    T = set(exps)-J
    h = {q:output(q**e) for q,e in exps.items()}
    def part(x, bases):
        return prod(p**e for p,e in factorint(x).items() if p in bases)
    W = prod(part(h[p],J) for p in J)
    V = prod(part(h[p],J) for p in T)
    H = prod(h[p] for p in T)
    L = {p for p in J if part(h[p],T)==1}
    mers = {p for p in T if h[p]==1 and exps[p]==1}
    M = sum(any(h[q]%p==0 for q in J) for p in mers)
    def weight(x):
        return prod((p if p in J else 1 if p in mers else 25)**e
                    for p,e in factorint(x).items())
    assert prod(p**exps[p] for p in J)==F*W*V
    assert n*2**sum(cost(p**exps[p]) for p in J)>=2**(3*a)*W*V*H
    Z = prod(weight(part(h[p],T)) for p in J)
    assert Z*prod(weight(h[p]) for p in T)==V*prod(weight(p)**exps[p] for p in T)
    assert 25**M*Z>=25**len(J-L)
    assert Z<=64*V*H**2
    assert (8*n*4**len(J)*5**M)**2 >= (2**(3*a)*W*5**len(J-L))**2*V
    print(n, "W", W, "V", V, "J", len(J), "T", len(T))

cases = 0
for q in primerange(7,10000):
    if q%8==7:
        for e in range(3,50,2):
            assert 5**e <= (8 if q==7 else 1)*output(q**e)
            cases += 1
print("odd powers",cases)
