"""Small exact checks for SupportLift and the compressed root count."""
from sympy import primerange, factorint
from collections import Counter
if not __debug__:
    raise RuntimeError("Enable assertions")
def v(x):
    assert x>0
    return (x & -x).bit_length()-1
counts=Counter()
for q in primerange(3,20000):
    for s in range(1,11):
        u=(q**(1<<s)+1)//2
        a=v(q+1)+v(q-1)+s-2
        assert v(u-1)==a
        counts['valuations']+=1
        if u.bit_length()>49:continue
        primes=factorint(u)
        assert all(v(r-1)>=s+1 for r in primes)
        assert min(v(r-1) for r in primes)<=a
        if q%8 in (3,5):
            assert min(v(r-1) for r in primes)==s+1
            counts['exact levels']+=1
        counts['factored']+=1
for W in (4,8,16,32,64,128):
    for b in (1,2,3,4):
        D=1<<(4*b-1).bit_length()
        for k in (D,2*D,4*D):
            for r in primerange(3,5000):
                if (r-1)%(2*k):continue
                M=r
                while M**(2*b)<W**k:M*=r
                hits=[q for q in primerange(W,2*W) if pow(q,k,M)==M-1]
                compressed={q**(k//D) for q in hits}
                assert len(compressed)==len(hits)<=D
                assert all(z<M and pow(z,D,M)==M-1 for z in compressed)
                counts['moduli']+=1
                counts['hits']+=len(hits)
assert min(counts.values())>0
print(dict(counts))
