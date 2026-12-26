"""Finite two-adic capacity and cost controls for large v2(a)."""
from dycost55 import cost,prod
from fractions import Fraction
if not __debug__: raise RuntimeError("Enable assertions")
K=20996011
indices=[2,3,5,7,13,17,19,31,61,89,107,127,521,607,1279,
         2203,2281,3217,4253,4423,9689,9941,11213,19937,
         21701,23209,44497,86243,110503,132049,216091,
         756839,859433,1257787,1398269,2976221,3021377,
         6972593,13466917]
def possible(c,r):
    bounds=[(Fraction(c),Fraction(3*c,2))]+[(0,0)]*r
    for i in indices+[K]:
        for t in range(r):
            x,y=bounds[t]
            u,v=bounds[t+1]
            bounds[t+1]=max(u,y),max(v,2*x)
        if i==K:
            return [(x,y) for x,y in bounds if x>=2*i and y>=3*i]
        for t,(x,y) in enumerate(bounds):
            if x>=2*i and y>=3*i:
                a=min(x+i,y)
                bounds[t]=max(a,x),max(y,min(3*a/2,2*x))
assert prod(range(3,16,2))**2>2**33
print('feasible bounds at eight exceptions',possible(250,8))
assert not possible(250,8)
assert min(3**25//4,7**15//8,5**18//6)>2**33
assert cost(9,34)>2**33
