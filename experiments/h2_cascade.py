"""General cascade + abundance screen for the H4 children H1 (e=2) and H2 (e>=3).

Unique repeated odd prime z < 1269 with exponent e.  Demands from z^e+1 and
forced simple rows are capped at 1 (e at z); over-cap excludes (z, e) for
every a.  Survivors are then tested by the fixed abundance factor
K_{z,e} = (1 + z^{-e}) * prod_{forced p} (1 + 1/p):
total abundance (1+2^{-a}) * K_{z,e} * (seed factor >= 1) = 2 forces K < 2.

Results (asserted below):
- e = 2 (H1): cascade survivors 3,5,11,31,139,179,181,199,271,349,499;
  K > 2 excludes 31,179,349,499.  Remaining: 3,5,11,139,181,199,271.
- e = 3..18 (H2): survivors only
  (3,3),(7,3),(13,3),(3,4),(5,4),(7,4),(11,4),(3,5),(3,7),(3,11),(3,13),
  and every one has K < 2, so abundance does not exclude them further.
  e = 19, 20 were not completed (factorisation timeout in exploration).

Usage: python3 h2_cascade.py [--quick]   (--quick: e <= 10 plus z=3 checks)
"""
import sys
from collections import defaultdict
from fractions import Fraction as F

from sympy import primerange

import upn


def cascade_general(z, e):
    demand = defaultdict(int)
    for r, ee in upn.factorization(z ** e + 1).items():
        if r != 2:
            demand[r] += ee
    seen = set()
    work = [r for r in demand if r != z]
    while work:
        r = work.pop()
        if r in seen:
            continue
        seen.add(r)
        for t, ee in upn.successor_odd_factors((r, 1)).items():
            demand[t] += ee
            if t != z and t not in seen:
                work.append(t)
    bad = {p: d for p, d in demand.items() if d > (e if p == z else 1)}
    return bad, dict(demand), seen


def K_factor(z, e, forced):
    K = F(z ** e + 1, z ** e)
    for p in forced:
        K *= F(p + 1, p)
    return K


def survivors_for_e(e):
    out = []
    for z in primerange(3, 1269):
        bad, dem, forced = cascade_general(z, e)
        if not bad:
            out.append((z, forced, K_factor(z, e, forced)))
    return out


def main():
    quick = "--quick" in sys.argv

    print("=== H1 (e=2): cascade survivors and K test ===")
    h1 = survivors_for_e(2)
    print("cascade survivors:", [z for z, _, _ in h1])
    assert [z for z, _, _ in h1] == [3, 5, 11, 31, 139, 179, 181, 199, 271, 349, 499]
    remaining = []
    for z, forced, K in h1:
        print(f"z={z}: K={K} = {float(K):.6f}  K>2: {K > 2}")
        if K <= 2:
            remaining.append(z)
    print("H1 remaining after K test:", remaining)
    assert remaining == [3, 5, 11, 139, 181, 199, 271]

    emax = 10 if quick else 18
    print(f"\n=== H2: cascade survivors for e=3..{emax} ===")
    expected = {
        3: [3, 7, 13], 4: [3, 5, 7, 11], 5: [3], 6: [], 7: [3],
        8: [], 9: [], 10: [], 11: [3], 12: [], 13: [3], 14: [],
        15: [], 16: [], 17: [], 18: [],
    }
    for e in range(3, emax + 1):
        surv = survivors_for_e(e)
        zs = [z for z, _, _ in surv]
        print(f"e={e}: survivors {zs}")
        assert zs == expected[e], (e, zs)
        for z, forced, K in surv:
            assert K < 2
            print(f"   (z={z}, e={e}): forced={sorted(forced)} K={float(K):.6f} < 2")
    print("\nALL CHECKS PASS")


if __name__ == "__main__":
    main()
