"""Accounting tests. Synthetic trees test identities, not prime-power hypotheses."""
from collections import Counter
from fractions import Fraction as Q
from math import gcd, prod
from random import Random
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")
stats = Counter()
r, eta = Q(100000,36937), Q(1,20000)
x = 1/(6*r*(Q(2,3)+eta/2))
gamma = Q(1,3)+x*(1-r/3)
assert x == Q(36937,400015) and gamma == Q(136942,400015) > Q(34234,100000)
assert 1-gamma == Q(1,2)+x*(r*(1+eta/2)-1)
print("r", r, "transition", x, "exponent", gamma, float(gamma))

def walk(v):
    yield v
    for w in children[v]:
        yield from walk(w)

def paths(v):
    if not children[v]:
        yield [v]
    for w in children[v]:
        for tail in paths(w):
            yield [v]+tail

def check(root, real):
    tree = list(walk(root))
    assert len(set(tree)) == len(tree)
    for v in tree:
        assert X[v]+1 == (U[v]*prod(X[w] for w in children[v]))<<t[v]
    for path in paths(root):
        side = [w for v in path for w in children[v] if w not in path]
        H = [z for w in side for z in walk(w)]
        assert sorted(path+H) == sorted(tree)
        assert prod(X[z]+1 for z in H) == (prod(X[z] for z in H if z not in side)
                *prod(U[z] for z in H))<<sum(t[z] for z in H)
        d = {}
        for v,w in zip(path,path[1:]+[None]):
            d[v] = ((X[v]+1)>>t[v])//(1 if w is None else X[w])
            assert d[v] == U[v]*prod(X[z] for z in children[v] if z != w)
        assert prod(d.values()) == prod(U[v] for v in path)*prod(X[z] for z in side)
        for omit in path:
            counted = [v for v in tree if t[v]>=9 and v!=omit]
            charged = [v for v in path if t[v]>=9 and v!=omit] + [v for v in H if t[v]>=9]
            assert sorted(counted)==sorted(charged)
            if real and not counted and all(U[v]==1 for v in tree):
                leaves = [v for v in tree if not children[v]]
                assert any(X[v] in (3,7,31,127) for v in leaves) or leaves==[omit]
            stats['real decompositions' if real else 'synthetic decompositions'] += 1
            stats['interior omission of one'] += t[omit]==1 and omit not in (root,path[-1])
            stats['multiple side roots'] += len(side)>1
            stats['only large step omitted'] += t[omit]>=9 and not counted
    if "pair_callback" in globals():
        pair_callback(X,t,U,children,root,real)
    return tree

for n in [6,60,90,87360,146361946186458562560000]:
    X = {int(p):int(p**e) for p,e in factorint(n).items()}
    assert prod(v+1 for v in X.values())==2*n
    Y = X[2]+1
    odd = sorted(set(X)-{2})
    roots = [p for p in odd if Y%p==0]
    assert prod(gcd(X[p],Y) for p in roots)==Y
    split = [q for q in odd if sum((x+1)%q==0 for x in X.values())>1]
    children = {p:[q for q in odd if (X[p]+1)%X[q]==0] for p in odd}
    t = {p:((X[p]+1)&-(X[p]+1)).bit_length()-1 for p in odd}
    U = {p:prod(gcd(X[q],X[p]+1) for q in split) for p in odd}
    forest = [v for p in roots for v in check(p,True)]
    assert len(set(forest))==len(forest)
    assert not set(roots).intersection(w for p in odd for w in children[p])
    stats['known examples'] += 1
    stats['known trees'] += len(roots)

rng = Random(1052)
for i in range(600):
    size = rng.randint(1,32)
    children = {v:[] for v in range(size)}
    for v in range(1,size):
        children[rng.randrange(v)].append(v)
    X,t,U = {},{},{}
    for v in reversed(range(size)):
        U[v] = rng.choice([1,1,1,3,5,21])
        t[v] = rng.choice([1,1,1,2,5,8,9,13,51])
        if not children[v] and U[v]==1 and t[v]==1:
            t[v] = 2
        X[v] = (U[v]*prod(X[w] for w in children[v])<<t[v])-1
    check(0,False)
    stats['synthetic trees'] += 1
print(dict(stats))
