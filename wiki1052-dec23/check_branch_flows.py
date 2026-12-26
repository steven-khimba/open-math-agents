"""Finite tests for whole prefixes and the signed cut bounds."""
from itertools import product
from math import prod
from sympy import factorint

if not __debug__:
    raise RuntimeError("Enable assertions")


def forests(X, children, u, T):
    """Return all (signed value, leakage, cost, stops) for one retained row."""
    y = X[u]+1
    t = (y & -y).bit_length()-1
    if t >= T:
        yield -1, 1, 0, 1
    for b,d,s,k in packets(X, children, u, T):
        yield (b<<t)-1, d, s+t, k


def packets(X, children, u, T):
    """Choose any subset of whole children and retain the other factors."""
    y = X[u]+1
    f = y//(y & -y)//prod(X[v] for v in children[u])
    choices = [[(X[v], X[v], 0, 0), *forests(X,children,v,T)] for v in children[u]]
    for packet in product(*choices):
        yield (f*prod(p[0] for p in packet), f*prod(p[1] for p in packet),
               sum(p[2] for p in packet), sum(p[3] for p in packet))


def check():
    count = stops = 0
    for n in (6,60,90,87360,146361946186458562560000):
        factors = factorint(n)
        X = {int(p):int(p**e) for p,e in factors.items()}
        assert prod(x+1 for x in X.values())==2*n
        children = {u:[v for v in X if v!=2 and (x+1)%X[v]==0]
                    for u,x in X.items()}
        for T in range(3,int(factors[2])+1):
            for Y,D,S,k in packets(X,children,2,T):
                assert (Y-1)%(1<<T)==0 and Y!=1
                assert (1<<T)-1 <= abs(Y) <= D*min(1<<(S+k),3**S)
                count += 1
                stops += k>0
    print(count, "threshold/forest pairs,", stops, "with designated stops")


if __name__ == "__main__":
    check()
