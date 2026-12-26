"""Exact integer checks on each layer before the first binary supplier."""
from math import prod
from sympy import factorint
if not __debug__:
    raise RuntimeError("Enable assertions")
for n in (6,60,90,87360,146361946186458562560000):
    X={int(p):int(p**e) for p,e in factorint(n).items()}
    assert prod(x+1 for x in X.values())==2*n
    fac={u:factorint(x+1) for u,x in X.items()}
    checks=adjacent=0
    for z in X.keys()-{2}:
        last=seen={z}
        prior=None
        while True:
            layer={u for u in X if last.intersection(fac[u])}-seen
            assert layer
            if 2 in layer:
                break
            assert not any((seen-last).intersection(fac[u]) for u in layer)
            incoming=prod(v**int(fac[u].get(v,0)) for u in layer for v in last)
            first=prod(v for u in layer for v in last if v in fac[u])
            repeats=prod((X[u]+1)//int(prod(fac[u])) for u in layer)
            assert incoming*(X[z]+1)>=2**int(fac[z][2])*X[z]
            assert incoming<=first*repeats<=prod(last)**len(layer)*repeats
            targets=last|layer
            E=prod(v**int(fac[u].get(v,0)) for u in layer for v in targets)
            if prior is not None:
                assert prod(X[u] for u in last)<=prior*E
                adjacent+=1
            prior=E
            checks+=1
            last,seen=layer,seen|layer
    print(n,"nonempty pre-binary layers",checks,"adjacent pairs",adjacent)
