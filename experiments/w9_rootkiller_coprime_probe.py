"""Probe: killer moduli m with gcd(m-1, (t-1)/2)=1 (unique u-th root mod m).

For such m, for every admissible odd u | (t-1)/2 and every prime f == 7 (mod 8),
a is the UNIQUE residue mod m with a^u == H_f(t) (mod m). Test whether
(a+1)/2 is a nonzero nonresidue for all such (f, u) -- a restricted root-killer.
Also reproduce controls: killer moduli for 8191 and unrestricted counterexamples.
"""
from math import gcd
from sympy import isprime, divisors, n_order


def h_values(t, m):
    """H_f(t) mod m for prime f==7 mod 8, f in one period; returns dict H -> [classes]."""
    o = n_order(t % m, m)
    L = o * 8 // gcd(o, 8)
    vals = {}
    for f in range(7, 7 + L, 8):
        if gcd(f, L) != 1 and not (f > 1 and isprime(f)):
            continue
        h = (pow(t, f, m) + 1) * pow(t + 1, -1, m) % m
        vals.setdefault(h, []).append(f % L)
    return vals


def killer_moduli(t, mmax):
    out = []
    for m in range(3, mmax):
        if not isprime(m) or t % m == 0 or (t + 1) % m == 0:
            continue
        hv = h_values(t, m)
        if 0 in hv:
            continue
        e = (m - 1) // 2
        ok = True
        for h in hv:
            s = (h + 1) * pow(2, -1, m) % m
            if s == 0 or pow(s, e, m) != m - 1:
                ok = False; break
        if ok: out.append(m)
    return out


def restricted_rootkiller(t, m, verbose=False):
    """Return counterexample (H,u,a,s) or None. Requires gcd(m-1,(t-1)//2)==1."""
    assert gcd(m - 1, (t - 1) // 2) == 1, (t, m)
    qr = {(x * x) % m for x in range(m)}
    us = [int(u) for u in divisors((t - 1) // 2) if u % 2 == 1]
    hv = h_values(t, m)
    for h in hv:
        for u in us:
            # unique root: a = h^{u^{-1} mod (m-1)} if gcd(u,m-1)==1
            assert gcd(u, m - 1) == 1
            a = pow(h, pow(u, -1, m - 1), m)
            assert pow(a, u, m) == h
            s = (a + 1) * pow(2, -1, m) % m
            if s == 0 or s in qr:
                return h, u, a, s
    return None


def search(t, mmax):
    hits = []
    coprime_count = 0
    us = [int(u) for u in divisors((t - 1) // 2) if u % 2 == 1]
    for m in range(3, mmax):
        if not isprime(m):
            continue
        if gcd(m - 1, (t - 1) // 2) != 1:
            continue
        coprime_count += 1
        if t % m == 0 or (t + 1) % m == 0:
            continue
        hv = h_values(t, m)
        if 0 in hv:
            continue
        # quick u=1 killer test first (necessary)
        e = (m - 1) // 2
        if any(((h + 1) * pow(2, -1, m) % m) == 0 or pow((h + 1) * pow(2, -1, m) % m, e, m) != m - 1 for h in hv):
            continue
        ce = restricted_rootkiller(t, m)
        if ce is None:
            hits.append(m)
            print(f"  RESTRICTED ROOT-KILLER t={t} m={m} (#u={len(us)})", flush=True)
    print(f"t={t}: coprime moduli <{mmax}: {coprime_count}, restricted root-killers: {hits}", flush=True)
    return hits


if __name__ == "__main__":
    import sys
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    print("control killer moduli 8191:", killer_moduli(8191, mmax))
    assert killer_moduli(8191, 200000) == [17, 37, 101, 8101]
    for t in (131071, 524287, 2147483647):
        search(t, mmax)
