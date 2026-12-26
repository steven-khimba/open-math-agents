from fractions import Fraction as F
from sympy import factorint, primerange
def chains(x):
    y=x
    seen=set()
    while True:
        assert y<2**64
        if len(factorint(y))!=1:break
        p,e=next(iter(factorint(y).items()))
        if p in seen:break
        seen.add(p)
        yield tuple(sorted(seen)),p,e
        y=2*y-1
edges=[]
for q in primerange(3,101):
    for seen,p,e in chains(2*q-1):
        if e>=2 and p<=100:edges.append((q,p))
print('edges',edges)
def paths(x,used=()):
    for seen,p,e in chains(x):
        if set(used)&set(seen):continue
        end=p**e
        yield [x,end]
        if e>1:
            for z in paths(2*p-1,used+seen):
                yield [x,end]+z
def terms(z):
    for x,y in zip(z[::2],z[1::2]):
        while x<=y:
            yield x
            x=2*x-1
def explore(sets,a=F(1),seen=set(),seq=[]):
    if not sets:
        yield a,seq
    else:
        for path in [[]]+sets[0]:
            xs=list(terms(path))
            ps=[next(iter(factorint(x))) for x in xs]
            if seen.intersection(ps) or len(ps)!=len(set(ps)):continue
            v=a
            for x in xs:v*=F(x+1,x)
            if v<2:yield from explore(sets[1:],v,seen.union(ps),seq+xs)
for B in (17,):
    sets=[list(paths(2**t-1)) for t in primerange(2,B) if len(factorint(2**t-1))==1]
    sets+=[[[5,9]],[[13,49]]]
    a,seq=max(explore(sets))
    print(B,a,seq,float(2-a),float(F(16,2**B)))
    assert a==F(1073741824,538874105)
    assert a/(1-F(8,2**B))<F(1993,1000)
answers=[]
for exponent in range(1,9):
    allowed=[list(paths(2**t-1)) for t in primerange(2,exponent+2)
             if len(factorint(2**t-1))==1]+[[[5,9]],[[13,49]]]
    for abundance,xs in explore(allowed):
        if abundance*(2**exponent+1)==2**(exponent+1):
            from math import prod
            answers.append(2**exponent*prod(xs))
print('no active heads',sorted(set(answers)))
assert sorted(set(answers))==[6,60,90,87360]
