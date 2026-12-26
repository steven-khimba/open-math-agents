"""Path products, reduced ratios and the three-place numerical inequality."""
from fractions import Fraction as F
from math import prod
from collections import Counter
from sympy import factorint
if not __debug__: raise RuntimeError("Enable assertions")
counts=Counter()

def inspect(path):
    counts['paths']+=1
    x=[Q[v] for v in path]
    edges=[pay[v][w] for v,w in zip(path,path[1:])]
    o=[(z+1)//e for z,e in zip(x,edges)]
    j=[z//e for z,e in zip(x[1:],edges)]
    Y=x[-1]+1
    W=F(Y*prod(o),x[0]*prod(j))
    assert W==prod(F(z+1,z) for z in x)
    A=J=B=1
    for m in reversed(range(len(edges))):
        assert A*Y-B==J*x[m+1] and 0<B<=(len(x)-1-m)*A*J
        V=F(B,A*Y)
        f=W*(1-V)
        assert f==prod(F(z+1,z) for z in x[:m+1])
        assert f/(f-1)==F(f.numerator,f.numerator-f.denominator)
        counts['cuts']+=1
        counts['partial inputs']+=int(j[m]>1)
        A,J,B=o[m]*A,j[m]*J,o[m]*B+j[m]*J
    assert A*Y-B==J*x[0]
    for v in pay[path[-1]]:
        if v!=2 and v not in path: inspect(path+[v])

for n in (6,60,90,87360,146361946186458562560000):
    Q={int(q):int(q**e) for q,e in factorint(n).items()}
    assert prod(z+1 for z in Q.values())==2*n
    pay={v:{int(q):int(q**e) for q,e in factorint(z+1).items()} for v,z in Q.items()}
    for v in Q:
        if v!=2: inspect([v])
for d in range(2,101):
    for x in range(1,d+1):
        for y in range(1,d+1):
            z=min(d,2*d+1-x-y)
            assert d*(y*z+x*z+2*x*y)>4*x*y*z
            counts['degree comparisons']+=1
print(counts)
