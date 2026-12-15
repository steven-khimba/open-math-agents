"""Stream 5b: restricted root-killer moduli coprime to (t-1)/2.

For Mersenne candidates t in {131071, 524287, 2147483647} (and control 8191):
search odd prime moduli m < mmax with gcd(m-1, (t-1)/2) = 1.  For such m the
map x -> x^u on F_m^* is a bijection for every admissible odd u | (t-1)/2, so
a = the actual branching base satisfies a == H_f(t)^{u^{-1}} (mod m) uniquely,
and (a+1)/2 being a square (case c=b, k even) can be tested for ALL (f,u).

A modulus is a restricted root-killer if for every prime f == 7 (mod 8) and
every odd u | (t-1)/2, with a the unique u-th root of H_f(t) mod m,
(a+1)/2 is a nonzero nonresidue mod m.  (u=1 included: ordinary killer.)

Controls asserted: killer moduli (<200000) for 8191 == [17,37,101,8101];
unrestricted counterexamples from w9_killer_search.py reproduced.
Early-break evaluation: most moduli fail at the first f class.
"""
import sys
from math import gcd

from sympy import divisors, isprime


def primes_upto(n):
    bs = bytearray(b"\x01") * (n + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i:n + 1:i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if bs[i]]


_SMALL = primes_upto(100000)


def factorint_small(n):
    out = {}
    for p in _SMALL:
        if p * p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def order_mod(a, m):
    """Multiplicative order of a mod prime m (fast, m < 10^7)."""
    a %= m
    assert a != 0
    phi = m - 1
    fac = factorint_small(phi)
    o = phi
    for p in fac:
        while o % p == 0 and pow(a, o // p, m) == 1:
            o //= p
    return o


def period_L(t, m):
    o = order_mod(t % m, m)
    return o * 8 // gcd(o, 8)


def f_classes(L):
    for f in range(7, 7 + L, 8):
        if gcd(f, L) != 1 and not (f > 1 and isprime(f)):
            continue
        yield f


def h_at(t, f, m):
    return (pow(t, f, m) + 1) * pow(t + 1, -1, m) % m


def killer_u1(t, m, hclasses=None):
    """True iff (H_f+1)/2 nonzero nonresidue for all prime f=7 mod 8 (early break)."""
    L = period_L(t, m)
    inv2 = pow(2, -1, m)
    e = (m - 1) // 2
    hs = []
    for f in f_classes(L):
        h = h_at(t, f, m)
        hs.append(h)
        s = (h + 1) * inv2 % m
        if s == 0 or pow(s, e, m) != m - 1:
            return False, hs
    return True, hs


def killer_moduli(t, mmax):
    out = []
    for m in range(3, mmax):
        if not isprime(m) or t % m == 0 or (t + 1) % m == 0:
            continue
        ok, _ = killer_u1(t, m)
        if ok:
            out.append(m)
    return out


def restricted_counterexample(t, m, hs):
    """First (H,u,a,s) with s=(a+1)/2 zero/QR, a unique u-th root of H; None if none."""
    qr = {(x * x) % m for x in range(m)}
    us = [int(u) for u in divisors((t - 1) // 2) if u % 2 == 1]
    for h in set(hs):
        for u in us:
            a = pow(h, pow(u, -1, m - 1), m)
            assert pow(a, u, m) == h
            s = (a + 1) * pow(2, -1, m) % m
            if s == 0 or s in qr:
                return h, u, a, s
    return None


def main():
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    assert killer_moduli(8191, 200000) == [17, 37, 101, 8101], "control failed"
    print("control: killer moduli for 8191 OK", flush=True)
    # unrestricted counterexamples (w9_killer_search.py) reproduced quickly:
    sys.path.insert(0, ".")
    import w9_killer_search as wk
    for t, m in [(131071, 13), (524287, 5), (8191, 17)]:
        ce = wk.root_counterexample(t, m)
        assert ce is not None, (t, m)
    print("control: unrestricted root-killer counterexamples reproduced", flush=True)
    for t in (131071, 524287, 2147483647):
        half = (t - 1) // 2
        us = [int(u) for u in divisors(half) if u % 2 == 1]
        hits = []
        coprime = 0
        for m in range(3, mmax):
            if not isprime(m) or gcd(m - 1, half) != 1:
                continue
            coprime += 1
            if t % m == 0 or (t + 1) % m == 0:
                continue
            ok, hs = killer_u1(t, m)
            if not ok:
                continue
            ce = restricted_counterexample(t, m, hs)
            print(f"  t={t} m={m}: u=1 killer, coprime; restricted counterexample: {ce}", flush=True)
            if ce is None:
                hits.append(m)
        print(f"t={t}: coprime moduli <{mmax}: {coprime}  #u={len(us)}  restricted root-killers: {hits}", flush=True)


if __name__ == "__main__":
    main()
