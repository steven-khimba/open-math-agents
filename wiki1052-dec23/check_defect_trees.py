"""Finite local controls, including arbitrary branching and repeated reached bases.
Synthetic trees check identities only. They are not candidates for unitary perfection.
"""
from collections import Counter
from itertools import product
from math import prod
from random import Random

rng=Random(1052)
stats=Counter()

def test(children,E):
    def visit(i):
        # Polynomial dictionary of degree and total coefficient.
        poly={0:1}
        count=1
        x=1
        for w in children[i]:
            sub,n,y=visit(w)
            count*=n
            x*=y
            new=Counter()
            for r,c in poly.items():
                for j,d in sub.items(): new[r+j]+=c*d
            poly=new
        stats['branch vertices below 2']+=int(i!=0 and len(children[i])>1)
        out=Counter({0:1})
        if E[i]>1: out[int(i!=0)]+=E[i]-1
        for r,c in poly.items():
            if r: out[r+int(i!=0)]+=E[i]*c
        value=(1 if i==0 else 2)*E[i]*x-int(i!=0)
        assert sum(c<<r for r,c in out.items())==value
        assert len(out)<=count+int(E[i]>1)
        return out,count+int(E[i]>1),value
    poly,_,value=visit(0)
    poly[0]-=1
    assert sum(poly.values())==prod(E)-1
    if value>1 and not (value-1)&(value-2):
        a=(value-1).bit_length()-1
        d=min(r for r in poly if poly[r])
        D=(prod(E)-1).bit_length()
        K=sum(c>0 for c in poly.values())
        assert a<=d+prod(E)-2 and a<=d+(D-1)*K
        stats['power of two outputs']+=1
    stats['trees']+=1

# X=17 with child 9, then 5. The final payment to 3 prevents global balance.
# X=29 gives the fork 29+1=2*3*5.
test([[1],[2],[3],[]],[1,1,1,3])
test([[1],[2,3],[],[]],[1,1,2,3])
for N in range(1,7):
    for par in product(*(range(i) for i in range(1,N+1))):
        kids=[[] for _ in range(N+1)]
        for i,p in enumerate(par,1): kids[p].append(i)
        for _ in range(15):
            E=[rng.randint(1 if child else 2,4) for child in kids]
            test(kids,E)
for n in range(1,100):
    for t in (1,2,3,7,10):
        E=[1]*n+[1+2**t]
        test([[i+1] for i in range(n)]+[[]],E)
# At a power of three with E=1 the odd product must have residue 2.
for e in range(1,301):
    z=3**e
    if (z+1)%4==2:
        assert ((z+1)//2)%3==2
        stats['unit-cost powers of three']+=1
for x in range(3,10000,2):
    if x%3==2: assert ((x+1)//2)%3==0
print(dict(stats))
