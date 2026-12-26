"""Local checks from SixAudit.md. Run with assertions enabled."""
if not __debug__: raise RuntimeError("Enable assertions")
from sympy import primerange
Q = list(primerange(3, 14005208))
print(len(Q))
R = Q[:]
for l in (3, 5, 11, 13, 19, 29, 37, 53, 59):
    assert len({pow(2, j, l) for j in range(l-1)}) == l-1
    R = [q for q in R if pow(q, (l-1) & -(l-1), l) == 1]
    print(l, len(R))
assert not R
for j in range(15, 115):
    R = Q[:]
    for r in primerange(3, 10001):
        if not R:
            break
        t = r*r
        def ok(q):
            z = pow(q, 1 << j, t)
            hits = 0
            for i in range(1, j+2):
                v = z - 1 + (1 << i)
                if v % r == 0:
                    hits += 1
                    if v % t or hits > 1:
                        return False
            return True
        if len(R) > t:
            good = [ok(q) for q in range(t)]
            R = [q for q in R if good[q % t]]
        else:
            R = [q for q in R if ok(q)]
    assert not R, (j, R[:10])
    if j%10==0 or j==15: print(j, r, flush=True)
from sympy import primerange
Q = list(primerange(3, 14005208))
print([q for q in Q if pow(2,q-1,q*q)==1])
assert all(pow(2,q-1,q**3)!=1 for q in Q)
