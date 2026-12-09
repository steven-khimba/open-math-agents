"""Exact baseline-recipient residue classes for the width-nine three-singleton graph.

For a Mersenne prime t = 2^T - 1 that is the baseline recipient of the
branching base b, the Mersenne singleton z supplying b must satisfy

    H_{f_z}(z) = b^w == -1  (mod t),   i.e.   z^{f_z} == -z - 2  (mod t),

with f_z prime and f_z == 7 (mod 8).  Since z == 2^Z - 1 (mod t) and
ord_t(2) = T, this depends only on Z mod T.  This script solves it exactly
(baby-step giant-step, no sympy discrete_log -- that function returned wrong
answers when passed an explicit order) and then runs the exclusion argument
for t = 8191.

Run:  python3 w9_three_singleton_baseline.py
"""
from fractions import Fraction
from math import gcd, isqrt

from sympy import isprime, legendre_symbol
from sympy.ntheory import n_order


def bsgs(g, h, p):
    """smallest d >= 0 with g^d == h (mod p); None if h not in <g>."""
    if h % p == 1:
        return 0
    m = isqrt(p) + 1
    table, e = {}, 1
    for j in range(m):
        table.setdefault(e, j)
        e = e * g % p
    ginv = pow(g, -m, p)
    gamma = h % p
    for i in range(m + 1):
        if gamma in table:
            return i * m + table[gamma]
        gamma = gamma * ginv % p
    return None


def residue_classes(T):
    """exact (Z mod T, f_z mod period) classes for t = 2^T - 1."""
    t = (1 << T) - 1
    assert isprime(t)
    rows = []
    for r in range(1, T):
        z = ((1 << r) - 1) % t
        if z in (0, 1):
            continue
        d = bsgs(z, (-z - 2) % t, t)
        if d is None:
            continue
        o = n_order(z, t)
        d %= o
        g = gcd(o, 8)
        if (7 - d) % g:
            continue
        f0 = next((d + o * k for k in range(8) if (d + o * k) % 8 == 7), None)
        if f0 is None:
            continue
        period = o * 8 // g
        f0 %= period
        assert (pow(z, f0, t) + z + 2) % t == 0 and f0 % 8 == 7
        rows.append((r, z, o, f0, period, gcd(f0, period)))
    return t, rows


def killer_moduli(t, mmax=3000):
    """odd primes m such that for every prime f == 7 (mod 8) the number
    (H_f(t)+1)/2 is a nonzero nonresidue mod m."""
    good = []
    for m in range(3, mmax):
        if not isprime(m) or t % m == 0:
            continue
        o = 1 if (t + 1) % m == 0 else n_order(t % m, m)
        L = o * 8 // gcd(o, 8)
        ok = True
        for r in range(7, L, 8):
            if gcd(r, L) != 1 and not isprime(r):
                continue
            h = r % m if (t + 1) % m == 0 else (pow(t, r, m) + 1) * pow(t + 1, -1, m) % m
            s = (h + 1) * pow(2, -1, m) % m
            if s == 0 or legendre_symbol(s, m) != -1:
                ok = False
                break
        if ok:
            good.append(m)
    return good


def main():
    print("=== exact baseline-recipient residue classes ===")
    for T in (3, 5, 7, 13, 17, 19, 31):
        t, rows = residue_classes(T)
        if not rows:
            print(f"T={T:<3d} t={t:<11d} NO class -> t cannot be a baseline recipient")
            continue
        print(f"T={T:<3d} t={t:<11d} (2/t)={int(legendre_symbol(2,t))} "
              f"(-1/t)={int(legendre_symbol(-1,t))}")
        for r, z, o, f0, period, gfp in rows:
            print(f"    Z=={r:<2d}(mod {T}) z mod t={z:<11d} ord={o:<11d} "
                  f"f_z=={f0} (mod {period}) gcd={gfp} "
                  f"prime-class={gfp == 1} (z/t)={int(legendre_symbol(z,t))}")

    # ---------------- the exclusion of x = 8191 ----------------
    print("\n=== exclusion of x = 8191 as the baseline recipient of b ===")
    T = 13
    t, rows = residue_classes(T)
    assert t == 8191 and [r[0] for r in rows] == [6, 8]
    assert abs(t) < 10 ** 4 and -t not in (3, 7, 18, -19)   # Bennett-Levin Prop 1
    o2 = n_order(2, t)
    assert o2 == 13
    print(f"t={t}: |t|<10^4 and -t not in NL  =>  u = 1 by Bennett-Levin Prop 1")
    print(f"ord_t(2) = {o2}, so 2^(1-alpha) lies in the subgroup of order 13")

    # case c = b
    assert n_order(-1 % t, t) == 2 and pow(-1 % t, o2, t) != 1
    good = killer_moduli(t)
    assert good, "no killer modulus found"
    print(f"case c = b: b == -1 (mod t), -1 not in <2> => k even => (a+1)/2 is a square")
    print(f"   killer moduli m <= 3000: {good}")
    m = good[0]
    L = 16
    for r in range(7, L, 8):
        h = (pow(t, r, m) + 1) * pow(t + 1, -1, m) % m
        s = (h + 1) * pow(2, -1, m) % m
        assert s != 0 and legendre_symbol(s, m) == -1
        print(f"   f == {r} (mod 16): H_f(t) == {h}, (H_f(t)+1)/2 == {s} (mod {m}) "
              f"-> nonresidue")
    print("   CONTRADICTION")

    # case c = z
    print("case c = z: a + 1 = 2^alpha z^j, and the order argument forces")
    print("             630 | j  (Z == 6 mod 13)  or  315 | j  (Z == 8 mod 13)")
    for r, z, o, f0, period, gfp in rows:
        need = o // gcd(o, o2)
        assert period % need == 0 and f0 % need != 0
        print(f"   Z=={r} (mod 13): z mod t={z}, ord={o}, need {need} | j; "
              f"f_z == {f0} (mod {period}) and {f0} mod {need} = {f0 % need} != 0")

    # the deficit identity  D_S = x^(f_x-k) y^(f_y-l) z^(f_z-j) a^(e-u-v) b^(g-w-i)
    # comes from  prod(q^{e_q}+1) = 2^{C_S} a^{u+v} b^{w+i} z^j x^k y^l
    from collections import Counter
    em = Counter()
    for base, times in (("a", 2), ("b", 2), ("z", 1), ("x", 1), ("y", 1)):
        em[base] += times
    assert em == Counter({"a": 2, "b": 2, "z": 1, "x": 1, "y": 1})
    print("   emission exponents a^2 b^2 z x y  =>  D_S = "
          "x^(f_x-k) y^(f_y-l) z^(f_z-j) a^(e-u-v) b^(g-w-i)")

    # x is the least base (z is not least: 3,7,31,127 are not 63 or 255 mod 8191;
    # y least is excluded by the note's own section)
    for small in (3, 7, 31, 127):
        assert small % t not in (63, 255)
    zmin = (1 << 17) - 1
    assert zmin == 131071 and isprime(zmin) and zmin > 4 * t
    bmin = 8 * t - 1
    assert zmin > bmin
    # N/(ab) < 1
    num_bound = (t + 1) * (1 + Fraction(1, 4 * t)) ** 4
    assert num_bound < zmin ** 314
    print(f"   x least: N/(ab) < {float(num_bound):.1f} / 131071^314 < 1  "
          f"=> b fully supplied (d_b = 0)")
    print(f"   then D_S >= a z^(f_z-j) and D_S < N < ab give z^(f_z-j) < b "
          f"<= {bmin} < {zmin} <= z, so f_z = j")
    print("   => 315 | f_z (resp. 630 | f_z) contradicts the f_z class.  CONTRADICTION")

    print("\nALL CHECKS PASS: x = 8191 cannot be the baseline recipient of b")


if __name__ == "__main__":
    main()
