"""Killer moduli for the remaining three-singleton candidates, and the
root-killer test for general output exponent u.

A killer modulus for t is an odd prime m such that for every prime
f == 7 (mod 8), (H_f(t)+1)/2 is a nonzero nonresidue mod m.  When u = 1
this excludes case c = b (where (a+1)/2 must be a square).  For general
odd u | (t-1)/2 one only knows a^u == H_f(t) (mod m), so a is a u-th root;
the root-killer test checks whether EVERY such root still gives a
nonresidue.  It fails, with explicit counterexamples printed below.
"""
from math import gcd

from sympy import isprime, divisors
from sympy.ntheory import n_order


def killer_moduli(t, mmax):
    out = []
    for m in range(3, mmax):
        if not isprime(m) or t % m == 0 or (t + 1) % m == 0:
            continue
        o = n_order(t % m, m)
        L = o * 8 // gcd(o, 8)
        e = (m - 1) // 2
        ok = True
        for f in range(7, 7 + L, 8):
            if gcd(f, L) != 1 and not (f > 1 and isprime(f)):
                continue
            h = (pow(t, f, m) + 1) * pow(t + 1, -1, m) % m
            s = (h + 1) * pow(2, -1, m) % m
            if s == 0 or pow(s, e, m) != m - 1:
                ok = False
                break
        if ok:
            out.append(m)
    return out


def h_values(t, m):
    o = n_order(t % m, m)
    L = o * 8 // gcd(o, 8)
    vals = {}
    for f in range(7, 7 + L, 8):
        if gcd(f, L) != 1 and not (f > 1 and isprime(f)):
            continue
        h = f % m if (t + 1) % m == 0 else (pow(t, f, m) + 1) * pow(t + 1, -1, m) % m
        vals.setdefault(h, []).append(f % L)
    return vals


def root_counterexample(t, m):
    """first (H, u, a, (a+1)/2) with a^u == H (mod m), u odd, u | (t-1)/2,
    and (a+1)/2 a square or zero mod m; None if there is none."""
    qr = {(x * x) % m for x in range(m)}
    us = [u for u in divisors((t - 1) // 2) if u % 2 == 1]
    for h in h_values(t, m):
        for u in us:
            for a in range(m):
                if pow(a, u, m) == h:
                    s = (a + 1) * pow(2, -1, m) % m
                    if s == 0 or s in qr:
                        return h, u, a, s
    return None


def main():
    print("=== killer moduli ===")
    for t in (131071, 524287, 2147483647):
        ks = killer_moduli(t, 200000)
        print(f"t={t}: killer moduli < 200000: {ks}")
    assert killer_moduli(8191, 200000) == [17, 37, 101, 8101]  # control

    print("\n=== root-killer test (general u) ===")
    for t, m in [(131071, 13), (131071, 521), (524287, 5), (524287, 89),
                 (524287, 149), (8191, 17)]:
        ce = root_counterexample(t, m)
        print(f"t={t} m={m}: counterexample (H,u,a,(a+1)/2) = {ce}")
        assert ce is not None
    print("\nConfirmed: no tested killer modulus is a root-killer for general u,")
    print("so the killer-modulus argument does not extend past u = 1 by this route.")


if __name__ == "__main__":
    main()
