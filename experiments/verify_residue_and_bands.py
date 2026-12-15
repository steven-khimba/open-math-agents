"""Numeric check of the 2037343 residue test and of the 1673160 band counting
bound, on the five known unitary perfect numbers.

2037343 (verbatim):
    For a path prefix from r through x, let b<=a be its binary charge, H its
    abundance product, D=A/r and W any divisor of its marked output (all
    payments from prefix rows to repeated odd primes).  Take h to be the least
    positive residue of -2^(a-b) modulo DW, using DW itself for residue zero.
    Then
        (2^b h-1) 2^(b_x-1) M_x < 2A.
    Indeed rH=2^b T for an odd integer T divisible by W, retaining every side
    factor.  Since H>1, DT-2^(a-b) is positive and at least h.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import gcd, log2, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import upn

NAMES = [("6", 6), ("60", 60), ("90", 90), ("87360", 87360),
         ("Wall", upn.KNOWN_UPNS[-1])]


def forest(n):
    fac = upn.factorization(n)
    a = fac.get(2, 0)
    odd = {p: e for p, e in fac.items() if p != 2}
    simple = sorted(p for p, e in odd.items() if e == 1)
    repeated = sorted(p for p, e in odd.items() if e >= 2)
    odd_out = {}
    for p, e in sorted(fac.items()):
        x = p**e
        odd_out[x] = {q: m for q, m in upn.factorization(x + 1).items() if q != 2}
    payer = {}
    for p in simple:
        ps = [x for x in odd_out if x != p and p in odd_out[x]]
        payer[p] = ps[0] if ps else None
    children = {x: [] for x in odd_out}
    for p in simple:
        if payer[p] is not None:
            children[payer[p]].append(p)
    return a, odd, simple, repeated, odd_out, payer, children


def divisors(m):
    ds = []
    i = 1
    while i * i <= m:
        if m % i == 0:
            ds.append(i)
            if i != m // i:
                ds.append(m // i)
        i += 1
    return sorted(ds)


def subtree(x, children):
    sub, stack = [], [x]
    while stack:
        y = stack.pop()
        sub.append(y)
        stack.extend(children[y])
    return sub


def least_pos_residue(val, mod):
    r = val % mod
    return mod if r == 0 else r


def main():
    print("#" * 78)
    print("# 2037343 residue test on the known UPNs")
    print("#" * 78)
    for name, n in NAMES:
        a, odd, simple, repeated, odd_out, payer, children = forest(n)
        A = 2**a + 1
        roots = [p for p in simple if A % p == 0]
        print(f"  {name}: a={a} A=2^a+1={A}  simple odd r | A: {roots}")
        if not roots:
            print("    (no simple odd prime divides A; the test has no instance)")
            continue
        for r in roots:
            D = A // r
            # walk every path prefix from r downward
            stack = [(r, [r])]
            while stack:
                x, prefix = stack.pop()
                b = sum(upn.valuation(y + 1, 2) for y in prefix)
                H = prod(Fraction(y + 1, y) for y in prefix)
                T_frac = Fraction(r) * H / Fraction(2**b)
                assert T_frac.denominator == 1, (name, r, prefix, T_frac)
                T = int(T_frac)
                marked = 1
                for y in prefix:
                    for q, m in odd_out[y].items():
                        if q in repeated:
                            marked *= q**m
                sub = subtree(x, children)
                b_x = sum(upn.valuation(y + 1, 2) for y in sub)
                M_x = 1
                for y in sub:
                    for q, m in odd_out[y].items():
                        if q in repeated:
                            M_x *= q**m
                print(f"    r={r} prefix={prefix} b={b} H={float(H):.6f} "
                      f"T=rH/2^b={T} marked={marked} D=A/r={D}"
                      f"{'' if b <= a else '   ** HYPOTHESIS b<=a VIOLATED **'}")
                print(f"      x={x} b_x={b_x} M_x={M_x} "
                      f"2^(b_x-1)M_x={2**(b_x-1)*M_x} 2A={2*A}")
                for W in divisors(marked):
                    h = least_pos_residue(-2**(a - b), D * W)
                    hl = least_pos_residue(-2**(a - b), D * W // gcd(D, W))
                    lhs = DT_minus = D * T - 2**(a - b)
                    final = (2**b * h - 1) * 2**(b_x - 1) * M_x
                    print(f"      W={W:<5} DW={D*W:<6} gcd(D,W)={gcd(D,W)} "
                          f"h_DW={h:<6} h_lcm={hl:<6} "
                          f"DT-2^(a-b)={lhs} >= h_DW: {lhs >= h} "
                          f">= h_lcm: {lhs >= hl}")
                    print(f"            (2^b h - 1)*2^(b_x-1)*M_x = {final} "
                          f"< 2A={2*A}: {final < 2*A}")
                for c in children[x]:
                    stack.append((c, prefix + [c]))

    print()
    print("#" * 78)
    print("# 1673160 band counting bound: at most log(x+1)/log B band primes")
    print("#" * 78)
    for name, n in NAMES:
        a, odd, simple, repeated, odd_out, payer, children = forest(n)
        rep_rows = {q**e for q, e in odd.items() if e >= 2}
        # group simple primes by source
        src_of = {}
        for p in simple:
            x = payer[p]
            chain = [p]
            while x is not None and x != 2**a and x not in rep_rows:
                chain.append(x)
                x = payer[x]
            src_of[p] = x
        print(f"  {name}:")
        for src in sorted({s for s in src_of.values() if s is not None}):
            ps = [p for p in simple if src_of[p] == src]
            for j in range(0, 30):
                B = 2**j
                band = [p for p in ps if B <= p - 1 < 2 * B]
                if not band:
                    continue
                pr = prod(band)
                cnt_ok = len(band) <= log2(src + 1) / log2(B)
                print(f"    src={src:<8} B={B:<5} band={band} prod={pr} "
                      f"<= x+1={src+1}: {pr <= src+1}   "
                      f"count={len(band)} <= log2(x+1)/log2(B)="
                      f"{log2(src+1)/log2(B):.3f}: {cnt_ok}")
        # global product bound over all sources
        srcs = {2**a} | rep_rows
        tot = prod(x + 1 for x in srcs)
        print(f"    prod over sources (x+1) = {tot} <= 2^(a+1)c = "
              f"{2**(a+1)*prod(q**e for q,e in odd.items() if e>=2)}")


if __name__ == "__main__":
    main()
