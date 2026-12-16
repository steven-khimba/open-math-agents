"""Possible reductions on the norm torus at 23. Scale the residue variable by 5."""
from moments import mul,power
from itertools import combinations_with_replacement
from collections import Counter

def choices(n):
    for d in range(n//3+1):
        if (n-3*d)%2:continue
        f=(n-3*d)//2
        yield d,1+max(d,f,2*min(f,d))
def good(poly):
    n=len(poly)-1
    return not any(poly[max(0,n-22):23])

def test(groups):
    if not groups:
        yield [],[1]
        return
    b,n=groups[0]
    for ds,h in test(groups[1:]):
        for d,r in choices(n):
            yield [(d,r)]+ds,mul(h,power(b,r))
def families():
    for s in [-1,1]:
        yield [([s,1],92)]
    yield [([1,1],46),([-1,1],46)]
    for i in range(23):
        if i in (2,21):continue
        yield [([1,i,1],46)]
        for s in [-1,1]:
            yield [([s,1],46),([1,i,1],23)]
        for j in range(i+1,23):
            if j not in (2,21):yield [([1,i,1],23),([1,j,1],23)]
    for i in range(23):
        for j in range(23):
            if pow((i*i-4*j)%23,11,23)==22:yield [([1,i,j+2,i,1],23)]
def run():
    tally=Counter()
    for groups in families():
        for ds,h in test(groups):
            d=sum((len(b)-1)*a for (a,_),(b,n) in zip(ds,groups))
            if d and good(h):
                tally[tuple((n,len(b)-1,a,r) for ((b,n),(a,r)) in zip(groups,ds))]+=1
    for tup,count in tally.items():print(tup,count)
if __name__=='__main__':run()
