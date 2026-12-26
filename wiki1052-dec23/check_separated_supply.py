"""Finite local controls, independent of global unitary perfection."""
from collections import Counter
from itertools import product
from math import gcd
if not __debug__: raise RuntimeError("Enable assertions")
counts=Counter()
for length in range(1,7):
    for word in product(range(1,7),repeat=length):
        for x in (1,2,4,7,8,11,13,14):
            states=[]
            for i in word:
                x=(pow(2,i,15)*x-1)%15
                if gcd(x,15)>1: break
                states.append(x)
            else:
                counts["pure walks"]+=1
                assert all(x%3==1 and x%5 in (1,2,3) for x in states)
                for x,y,i in zip(states,states[1:],word[1:]):
                    assert (x%5,y%5,i%4) in {(1,1,1),(1,2,3),(2,3,1),(3,3,3)}
for word in product((2,4,6,10,14,22,26),repeat=5):
    P,R=1,2
    for o in word:
        P*=o
        R+=P
    for u in (1,3,5,21,143):
        g=P*u//gcd(P*u,R)
        M=2*g
        for o in word:
            assert M%o==0
            M=g+M//o
            assert g<M<=2*g
        assert M*P==g*R
        counts["mixed recurrences"]+=1
print(dict(counts))
