"""One-sided certificate. Primality tests only discard composites by Fermat."""
from math import isqrt
if not __debug__:
    raise RuntimeError('Assertions required')
N = 128
K = 2*N+1

def mersenne(j):
    return (1<<j)-1

indices = [2]+[j for j in range(3,K+1,2)
               if all(j%r for r in range(2,isqrt(j)+1))
               and pow(3,mersenne(j)-1,mersenne(j))==1]
print('Possible indices through',K,indices, flush=True)

def representatives(n):
    v=[1]
    for j in indices:
        if j>=n:
            break
        v += [m*mersenne(j) for m in v]
    mask=mersenne(n)
    return {s*m & mask for s in (-1,1) for m in v}

def lift(b,k,u,d):
    # x represents p+1. The unique l modulo 2^k is sought below 2^d.
    # An actual solution must have l = -1 modulo 2^b.
    x=u<<b
    mod=1<<(k+b)
    mask=mod-1
    v=1-x
    a=mersenne(b)
    w=pow(v,a,mod)
    step=w*v & mask
    assert (w-1-x) % (1<<(2*b)) == 0
    for i in range(b,d):
        if (w-1-x) & (1<<(b+i)):
            w=w*step & mask
            a+=1<<i
        step=step*step & mask
    assert (w-1-x) % (1<<(b+d)) == 0
    if w==(1+x)&mask:
        assert pow(v,a,mod)==(1+x)&mask
        return a
    return None

def test(k,d,small):
    assert 2<=d<k
    count=0
    hits=[]
    for b in range(2,d+1):
        for u in representatives(k-b):
            count+=1
            a=lift(b,k,u,d)
            if a is None or a==3 or (a+1)%(1<<(b+1))==0:
                continue
            if small and pow(2,k-1,a)!=1:
                continue
            hits.append((k,b,a,u))
    print('precision',k,'exponent bits',d,'residues',count,'hits besides 3',sorted(hits),flush=True)
    return count,hits

total=0
candidates=[]
for k in indices[1:]:
    count,hits=test(k,(k+1)//2,True)
    total+=count
    candidates.extend(hits)
count,hits=test(K,N,False)
total+=count
candidates.extend(hits)
assert candidates==[(7,3,7,5)], candidates
assert all(m%16!=5 for m in (1,-1,3,-3))
assert (3**3+1)==4*7
print('Total representatives',total)
