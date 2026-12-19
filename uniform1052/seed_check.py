"""Odd squarefree case after applying the existing pure forest gap."""
from replay import factor
from math import prod

def test(a):
    pending=[2**a]
    seen=set()
    while pending:
        x=pending.pop()
        for p,v in factor(x+1).items():
            if p==2: continue
            if v!=1 or p in seen: return None
            seen.add(p)
            pending.append(p)
    n=2**a*prod(seen)
    if (2**a+1)*prod(p+1 for p in seen)==2*n: return n

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    assert 2**36+1>=2*20000000000
    vals=[(a,n) for a in range(1,36) if (n:=test(a))]
    print(vals)
    assert vals==[(1,6),(2,60),(6,87360)]
