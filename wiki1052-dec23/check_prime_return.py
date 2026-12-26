"""Finite checks for PrimeReturn.md. No factorisation of 2^p+1 required."""
from math import lcm
from sympy import primerange, isprime, n_order
from collections import Counter

def v2(n):
    return (n & -n).bit_length()-1

def period_test(p):
    D = int(n_order(3,p))
    B = int(n_order(2,p))
    return D % B == 0 and D//B % 2 == 1, D

def local_obstructions():
    # If an odd exponent h is forced into a residue class mod b,
    # every 4*3^h-1 then has the same divisibility by ell.
    for ell in primerange(5,1000):
        b = int(n_order(3,ell))
        for i in range(b):
            if (4*pow(3,i,ell)-1)%ell==0 and (b%2 or i%2):
                yield ell,b,i

def blocked(p,D,tests):
    for ell,b,i in tests:
        if ell>=2*p+1:
            break
        if lcm(2,D)%b:
            continue
        g = b if D%b==0 else b//2
        if pow(2*pow(3,i,p),D//g,p)==1:
            return True
    return False

def run():
    tests = list(local_obstructions())
    counts = Counter()
    actual = []
    for p in primerange(5,100001):
        counts['primes']+=1
        square = p%24 in (1,5,19,23)
        assert square == (pow(6,(p-1)//2,p)==1)
        possible,D = period_test(p)
        assert square or not possible
        counts['square']+=square
        counts['period']+=possible
        survive = possible and not blocked(p,D,tests)
        counts['auxiliary']+=survive
        if p>10000:
            continue
        counts['small']+=1
        # Independently enumerate all odd h, using the exact bound 3q <= 2^p+1.
        Y = (1<<p)+1
        z = 3
        residue = 3
        candidates = []
        for h in range(1,p,2):
            if 3*(4*z-1)>Y:
                break
            if (2*residue-1)%p==0:
                q = 4*z-1
                if Y%q==0:
                    assert survive or not isprime(q)
                    if isprime(q):
                        assert q < 2**64  # all reported positive primality tests
                        candidates.append((p,h,q))
            z*=9
            residue = residue*9%p
        actual.extend(candidates)
    print('primes in [5,100000], successive survivor counts',dict(counts))
    print('all (p,h,q) with p in [5,10000]',actual)
    shapes = Counter()
    for q in primerange(11,200001):
        t = v2(q+1)
        if t>2:
            continue
        m = (q+1)>>t
        h = 0
        while m%3==0:
            h+=1
            m//=3
        if m==1:
            expected = 1 if t==2 else (2 if h%2 else 3)
            assert v2(int(n_order(2,q))) == expected
            assert t==1 or h%2
            shapes[(t,h%2,expected)]+=1
    print('shape counts q in [11,200000], (t,h mod 2,v2(order))',dict(shapes))
if __name__=='__main__':
    run()
