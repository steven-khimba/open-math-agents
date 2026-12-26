"""Finite controls for BinaryPathMass and SixSize. Run with assertions."""
from itertools import product
from math import prod, log2

def step(x):
    y = x+1
    u = (y & -y).bit_length()-1
    return y >> u, u

def carries():
    count = 0
    for N in range(3, 12):
        mod = 1 << N
        for j in range(1, 6):
            for seed in range(1, 400):
                words = [((seed*57+i*97) % mod)|3 for i in range(j)]
                if seed % 2:
                    words[0] = (words[0] & ~2)|5
                E = ((-1)**j * pow(prod(words), -1, mod)) % mod
                total = E*prod(words)-(-1)**j
                M = prod(w.bit_count() for w in words)
                bits = (M-1)*E.bit_count()+(E-(-1)**j).bit_count()
                assert total > 0 and total % mod == 0
                assert N <= 2+bits-1
                assert N <= 2*(2+log2(E))*M
                count += 1
    return count

def reverse():
    count = 0
    for h in (13,17,19,31,61,89,127):
        p = (1 << h)-1
        for e in range(3, 300, 2):
            w,u = step(p**e)
            assert u == h and (w-e) % (1 << h) == 0
            d,x = 0,e
            while x>1:
                x,u = step(x)
                w,v = step(w)
                assert u == v
                d += u
                assert (w-x) % (1 << (h-d)) == 0
            assert d <= 2*log2(e)+2
            assert (w-1) % (1 << (h-d)) == 0
            count += 1
    return count

def eliminate():
    count = 0
    for es in product((1,2,3), repeat=2):
        ps = (13,17)
        M = prod(es)
        X = [p**e for p,e in zip(ps,es)]
        for gs in product(*(range(e+1) for e in es)):
            G = prod(p**g for p,g in zip(ps,gs))
            for s in range(1,6):
                for V in range(1,1<<s,2):
                    for c,D in product((1,3,5),repeat=2):
                        C = c*prod(X)//G
                        Z = (1<<s)*C-V
                        Y = D*Z*G
                        assert ((1<<s)*c*D*prod(X)-Y)**M == (D*V)**M*prod(
                            x**(M*g//e) for x,g,e in zip(X,gs,es))
                        for v in product((1,3,5),repeat=2):
                            A = D*prod(v)
                            if (1<<s)*c*A-1 <= V*A:
                                assert c == A == 1 and V == (1<<s)-1
                        count += 1
    return count

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    print('Carry cases', carries())
    print('Mersenne reverse cases', reverse())
    print('Shared-power identities', eliminate())
