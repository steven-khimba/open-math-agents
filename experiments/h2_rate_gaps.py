"""Finite checks for the ideal count and the two minimal rate regions."""
from itertools import product
from math import factorial, prod


def check(n,parents):
    children = [[] for _ in range(n+1)]
    for i,p in enumerate(parents,1):
        children[p].append(i)
    counts = [0]*(n+1)
    for i in reversed(range(n+1)):
        counts[i] = int(i!=0)+prod(counts[j] for j in children[i])
    big = counts[0] > 2**(n-1)
    internal = [i for i in range(1,n+1) if children[i]]
    expected = len(internal)<=1 or (
        len(internal)==2 and all(len(children[i])==1 and parents[i-1]==0 for i in internal))
    assert big == expected
    return big


for n in range(1,9):
    good = sum(check(n,p) for p in product(*(range(i) for i in range(1,n+1))))
    print(n,good,'of',factorial(n))


def passes(values,total):
    return all(2*(y-x)<=total for x,y in zip(values,values[1:]))


for a,c in product(range(1,201),repeat=2):
    fork = sorted({0,a,c,a+c})
    chain = [0,a,a+c]
    assert passes(fork,a+c) == (max(a,c)<=3*min(a,c))
    assert passes(chain,a+c) == (a==c)
print('40000 two-rate comparisons')
