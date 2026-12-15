"""Numeric checks of desk lemmas 1780418, 1781051, 1873808, 2037343
(schure1/Aster) on the five known unitary perfect numbers.

Nothing here is a proof; every line is an exact or floating check of a stated
inequality on the known solutions.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import floor, log, log2, prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import upn
from sympy import n_order

NAMES = [("6", 6), ("60", 60), ("90", 90), ("87360", 87360),
         ("Wall", upn.KNOWN_UPNS[-1])]


def rows_of(n):
    return [(p**e, p, e) for p, e in sorted(upn.factorization(n).items())]


def forest(n):
    """payer map for simple odd primes, plus odd outputs of every row."""
    fac = upn.factorization(n)
    a = fac.get(2, 0)
    odd = {p: e for p, e in fac.items() if p != 2}
    simple = sorted(p for p, e in odd.items() if e == 1)
    repeated = sorted(p for p, e in odd.items() if e >= 2)
    odd_out = {}
    for x, p, e in rows_of(n):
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


def H(p):
    return Fraction(p + 1, p - 1)


# ---------------------------------------------------------------- 1780418 (1)
def check_1780418_cutoff():
    print("#" * 78)
    print("# 1780418 lemma 1: H-telescoping cutoff")
    print("#" * 78)
    # identity (1+1/p) H(2p-1) = H(p), exact rationals
    ok = all(Fraction(p + 1, p) * H(2 * p - 1) == H(p)
             for p in [3, 5, 7, 11, 13, 17, 19, 23, 37, 79, 109, 157, 313])
    print(f"  exact identity (1+1/p)*H(2p-1) == H(p) on sample primes: {ok}")
    print("  r >= 2p-1 for a simple parent r paying p (2p | r+1): trivial,")
    print("  checked on all simple edges of the five known UPNs below.")
    for name, n in NAMES:
        a, odd, simple, repeated, odd_out, payer, children = forest(n)
        worst = None
        for p in simple:
            chain = [p]
            x = payer[p]
            rep_rows = {q**e for q, e in odd.items() if e >= 2}
            while x is not None and x != 2**a and x not in rep_rows:
                chain.append(x)
                x = payer[x]
            prod_path = prod(Fraction(y + 1, y) for y in chain)
            assert all(chain[i + 1] >= 2 * chain[i] - 1 for i in range(len(chain) - 1))
            ratio = prod_path / H(p)
            if worst is None or ratio > worst[1]:
                worst = (p, ratio, chain)
            assert prod_path <= H(p), (n, p)
        print(f"  {name:<7} all simple ancestor paths satisfy "
              f"prod(1+1/x) <= H(p); tightest p={worst[0]} chain={worst[2]} "
              f"ratio={float(worst[1]):.6f}")
    # comparison with our own deletion estimate  sum 1/(2^j(u-1)+1) < 2/(u-1)
    print("  our deletion estimate (width6-transfer-bound) bounds the same path")
    print("  by sum_j 1/(2^j(u-1)+1) < 2/(u-1); log H(u) = log(1+2/(u-1))")
    print("  <= 2/(u-1), so 1780418 gives the exact product form of our bound.")
    for u in (3, 5, 11, 109):
        print(f"    u={u:<5} H(u)={float(H(u)):.8f}  log H(u)={log(float(H(u))):.8f}"
              f"  2/(u-1)={2/(u-1):.8f}")


# ---------------------------------------------------------------- 1780418 (2)
def check_1780418_gcd():
    print()
    print("#" * 78)
    print("# 1780418 lemma 2: G^2 | c for G = gcd(2^a+1, prod_{q in Q}(q^e_q+1))")
    print("#" * 78)
    for name, n in NAMES:
        fac = upn.factorization(n)
        a = fac.get(2, 0)
        odd = {p: e for p, e in fac.items() if p != 2}
        c = prod(p**e for p, e in odd.items() if e >= 2)
        A = 2**a + 1
        Q = sorted(odd)  # the full list of odd prime divisors
        G = A
        for q in Q:
            G = upn.odd_part(G) if False else G
            from math import gcd
            G = gcd(G, q**odd[q] + 1)
        print(f"  {name:<7} a={a:<3} A=2^a+1={A:<8} c={c:<6} "
              f"Q={Q}  G={G}  G^2|c: {c % (G*G) == 0 if G else True}")
    # the note's worked example: odd a and odd v_5(N) force 3^2 | N
    print("  worked example 'odd a and odd v_5(N) force 3^2 | N':")
    for name, n in NAMES:
        fac = upn.factorization(n)
        a = fac.get(2, 0)
        v5 = fac.get(5, 0)
        if a % 2 == 1 and v5 % 2 == 1:
            print(f"    {name}: a={a} odd, v_5={v5} odd -> 3^2 | n: "
                  f"{n % 9 == 0}  (n={n})")
    print("    (only 90 has odd a and odd v_5 among the five known UPNs)")


# ---------------------------------------------------------------- 1781051
def Lcost(d):
    if d % 12 == 5:
        return 2 * d + 1
    if d % 12 == 11:
        return 8 * d + 1
    if d % 12 == 1:
        return 10 * d + 1
    return None


def check_1781051():
    print()
    print("#" * 78)
    print("# 1781051: lower bound on the odd powerful core")
    print("#" * 78)
    print("  arithmetic floors:")
    for d in (5, 25, 11, 55, 7, 35, 13, 65):
        print(f"    d={d:<4} d mod 12={d%12:<3} L(d)={Lcost(d)}")
    print(f"    ord_11(2)  = {n_order(2, 11)}  (note claims 10)")
    print(f"    ord_251(2) = {n_order(2, 251)}  (note claims 50)")
    print("  residue derivation r = 1 + 2dk, dk = 0 or 1 mod 4, dk = 2 mod 3:")
    for dmod, expect in ((5, 1), (11, 4), (1, 5)):
        best = None
        for k in range(1, 200):
            dk = dmod * k
            if dk % 4 in (0, 1) and dk % 3 == 2:
                best = k
                break
        print(f"    d = {dmod} mod 12 -> least k = {best} "
              f"(note claims {expect}); r = 1+2dk = {1 + 2*dmod*best}")
    print("  hypotheses on the five known UPNs (a = v_2(n) must be odd):")
    for name, n in NAMES:
        fac = upn.factorization(n)
        a = fac.get(2, 0)
        odd = {p: e for p, e in fac.items() if p != 2}
        c = prod(p**e for p, e in odd.items() if e >= 2)
        u = upn.valuation(a, 3) if a else 0
        labels = [l**j for l in range(5, 1000) if l % 6 == 5 and upn.is_prime(l)
                  for j in range(1, upn.valuation(a, l) + 1)] if a else []
        t = fac.get(3, 0)
        b = t - 1 - u
        nn = len(labels)
        print(f"    {name:<7} a={a:<3} odd_a={a%2==1}  u=v_3(a)={u}  "
              f"n=#labels={nn}  b=v_3(n)-1-u={b}  c={c}")
        if a % 2 == 1 and nn + u >= 1:
            print(f"      corollary applies: c >= 3^(1+u+n) = 3^{1+u+nn} = "
                  f"{3**(1+u+nn)}; holds: {c >= 3**(1+u+nn)}")
        else:
            print(f"      corollary hypothesis n+u>=1 FAILS ({nn}+{u}); "
                  f"bound is vacuous on this number")
        if a % 2 == 1 and nn > 0:
            Ls = sorted(Lcost(d) for d in labels)
            h = max(0, nn - b)
            cprime = prod(p**e for p, e in odd.items() if e >= 2 and p != 3)
            rhs = prod(Ls[:h])**2
            print(f"      c' (repeated odd primes other than 3) = {cprime}; "
                  f"h=max(0,n-b)={h}; bound c' >= (L_1..L_h)^2 = {rhs}; "
                  f"holds: {cprime >= rhs}")


# ---------------------------------------------------------------- 1873808
def check_1873808():
    print()
    print("#" * 78)
    print("# 1873808: pricing shared outputs after a fork")
    print("#" * 78)
    for name, n in NAMES:
        a, odd, simple, repeated, odd_out, payer, children = forest(n)
        rep_rows = {q**e for q, e in odd.items() if e >= 2}
        leaves = [p for p in simple if not children[p]]
        L = len(leaves)
        if L == 0:
            print(f"  {name:<7} no simple leaves")
            continue
        D = sum(upn.valuation(p + 1, 2) for p in leaves)
        O = prod(upn.odd_part(p + 1) for p in leaves)
        lhs = 2**D * O
        prod_p1 = prod(p + 1 for p in leaves)
        bound = 2**L * prod(range(2, L + 2))  # 2^L (L+1)!
        # the i-th smallest leaf prime >= 2i+1
        srt = sorted(leaves)
        ok_i = all(srt[i] >= 2 * (i + 1) + 1 for i in range(L))
        print(f"  {name:<7} leaves={leaves}")
        print(f"          L={L} D={D} O={O} 2^D*O={lhs} prod(p+1)={prod_p1} "
              f"equal={lhs == prod_p1}")
        print(f"          2^L*(L+1)! = {bound};  2^D O >= 2^L (L+1)!: {lhs >= bound}"
              f";  i-th smallest >= 2i+1: {ok_i}")
        # sharing refinement, m = max multiplicity of a complete odd output
        outs = [upn.odd_part(p + 1) for p in leaves]
        from collections import Counter
        cnt = Counter(outs)
        m = max(cnt.values())
        prod_out = prod(outs)
        lb = prod(2 * (i // m) + 1 for i in range(L))
        print(f"          complete odd outputs={outs} max multiplicity m={m}; "
              f"prod outputs={prod_out} >= prod_(i<L)(2 floor(i/m)+1)={lb}: "
              f"{prod_out >= lb}")
        # k rows with the same complete output cost >= k(k+1)/2
        for s, k in cnt.items():
            if k >= 2:
                charges = sorted(upn.valuation(p + 1, 2) for p in leaves
                                 if upn.odd_part(p + 1) == s)
                print(f"          k={k} rows share output s={s}: charges={charges}"
                      f" total={sum(charges)} >= k(k+1)/2={k*(k+1)//2}: "
                      f"{sum(charges) >= k*(k+1)//2}"
                      f";  3|s: {s % 3 == 0}")


# ---------------------------------------------------------------- 2037343
def check_2037343():
    print()
    print("#" * 78)
    print("# 2037343: charging a seed path for side branches")
    print("#" * 78)
    for name, n in NAMES:
        a, odd, simple, repeated, odd_out, payer, children = forest(n)
        rep_rows = {q**e for q, e in odd.items() if e >= 2}
        print(f"  {name:<7} a={a}")
        for x in simple:
            # subtree at x
            sub = []
            stack = [x]
            while stack:
                y = stack.pop()
                sub.append(y)
                stack.extend(children[y])
            b_x = sum(upn.valuation(y + 1, 2) for y in sub)
            # payments from subtree rows to repeated odd primes
            M_x = 1
            for y in sub:
                for q, m in odd_out[y].items():
                    if q in repeated:
                        M_x *= q**m
            H_x = prod(Fraction(y + 1, y) for y in sub)
            lhs = Fraction(2**b_x * M_x)
            rhs = Fraction(x) * H_x
            terminals = [y for y in sub if not children[y]]
            Lx = len(terminals)
            # formula b_x = floor(log2(x/M_x)) + 1
            val = log2(x / M_x)
            formula = floor(val) + 1
            print(f"    x={x:<6} subtree={sorted(sub)} terminals={sorted(terminals)}"
                  f" L={Lx}")
            print(f"           b_x={b_x} M_x={M_x} 2^b_x M_x={2**b_x*M_x} "
                  f"x*H_x={float(rhs):.6f} identity holds: {lhs == rhs}")
            print(f"           1<H_x<2: {1 < H_x < 2}  (H_x={float(H_x):.8f})"
                  f"   b_x == floor(log2(x/M_x))+1 = {formula}: {b_x == formula}")
            # path to one terminal spends at most b_x - (L-1)
            for t in terminals:
                path = [t]
                y = t
                while y != x:
                    y = payer[y]
                    path.append(y)
                cost = sum(upn.valuation(y + 1, 2) for y in path)
                print(f"           path x->{t}: {path[::-1]} cost={cost} "
                      f"<= b_x-(L-1)={b_x - (Lx - 1)}: {cost <= b_x - (Lx - 1)}")


if __name__ == "__main__":
    check_1780418_cutoff()
    check_1780418_gcd()
    check_1781051()
    check_1873808()
    check_2037343()
