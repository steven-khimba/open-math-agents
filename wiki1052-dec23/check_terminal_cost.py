"""Finite exact checks for TerminalCost and ShiftedTerminals."""
from fractions import Fraction as R
from collections import Counter
from itertools import product
from math import prod
from check_layer_fork import examples, v2

counts = Counter()

def replay(X, par, group, paid, outs, F, index, data, J, Q, b, c):
    counts['forests and decompositions'] += 1
    for d in F:
        G = {q for q in par if group[q] == d}
        extra = prod(X[q]//paid[par[q]][q] for q in G)
        O = prod(outs[q] for q in G)
        children = {q: sorted(r for r in G if par[r] == q) for q in G}
        leaves = {q for q in G if not children[q]}
        assert O % prod((X[q]+1)>>v2(X[q]+1) for q in leaves) == 0
        counts['groups'] += 1
        counts['nonempty'] += bool(G)
        for q in G:
            for r in children[q]:
                assert 2*X[q] >= 3*paid[q][r]
        for choice in product(*(a for a in children.values() if a)):
            nxt = dict(zip([q for q in children if children[q]], choice))
            paths = {}
            for q in G.difference(choice):
                cost = R(1,X[q])
                while q in nxt:
                    q = nxt[q]
                    cost += R(1,X[q])
                assert cost*X[q] <= 3*extra
                assert q not in paths
                paths[q] = cost
            assert paths.keys() == leaves
            assert sum(paths.values()) == sum(R(1,X[q]) for q in G)
            for B in {1} | {X[q]-j for q in G for j in (0,1)}:
                # The floor of log O suffices for the number of odd parts >1.
                logO = O.bit_length()-1
                assert B*sum(z for q,z in paths.items() if X[q]>B) <= 3*extra*(logO+4)
                counts['path tails'] += 1
                if extra == 1:
                    assert B*sum(R(1,X[q]) for q in G if X[q]>B) <= 3*(2*logO+(B+1).bit_length()-1+4)
                    counts['whole tails'] += 1

examples(replay)
assert counts['forests and decompositions'] == 1034 and counts['groups'] == 2051
print('five examples', dict(counts))

# Synthetic chains need not consist of prime powers. Only cancellation is tested.
def chain(u, b, word):
    p, l, g = 1, 1, R(1,2**b)
    X = 2**b*u-1
    inv = R(X,X+1)
    for t,m in word:
        X = (2**t*m)*X-1
        p *= 2**t*m
        l *= m
        g += R(1,2**b*p)
        inv *= R(X,X+1)
    assert X == 2**b*p*(u-g) and p*u <= 2*X and 0 < g <= 1
    assert inv == 1-g/u and p%l == 0
    return g,inv,l

pairs = 0
alphabet = list(product((1,2,3,4),(1,3,5)))
for n in range(4):
    for word in product(alphabet,repeat=n):
        for b in (1,2,5):
            u,w = 11,17
            g,i,l = chain(u,b,word)
            h,j,m = chain(w,b+1,word[::-1])
            k = 7*l*m
            assert k*u*i == k*(u-g)
            assert k*u*w*i*j == k*(u-g)*(w-h)
            pairs += 1
print('synthetic chain pairs', pairs)

assert [[(2**t*r-1)%5 for t in (1,3)] for r in range(1,5)] == [[1,2],[3,0],[0,3],[2,1]]
for r,t,m in product((1,2), range(1,17), (1,2)):
    assert sum((2**s*r*m-1)%3 != 0 for s in (t,t+1)) == 1
    if m == 1 and (2**t*r-1)%3:
        assert (2**t*r-1)%3 == 1
        assert r != 1 or t%2 == 1
x = R(101,200)
assert x**100*2**99 > 1 and 3**199 > 8**100
assert (1+R(300,198))/8 < R(1,3)
assert R(4,3)*(x/(1-x*x)+(x/(1-x)-x/(1-x*x))/8) < 1
x = R(18,25)
assert x**25*2**12 > 1
a = x/(1-x**4)
b = a*x**2
f3 = 1/(1-b)
f2 = 1+a*f3
f1 = (1+b*f2)/(1-a)
f4 = 1+a*f2+b*f1
assert 0 < b < a < 1 and max(f1,f2,f3,f4) < 165
assert 1+165*x/(1-x) < 500 and 500*x/(1-x)*R(10,7*3**8) < 1
d,e = R(1,25),R(1,100000)
powers = (1-d+e+R(99,100)*(d+e), R(4,5)+R(199,100)*(d+e), 1-d+e+R(96,100)*(d+e)+27*e)
assert max(powers)<1
print('residues and weights OK, exponents', *map(float,powers))
