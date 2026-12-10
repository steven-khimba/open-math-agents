"""Resolve incomplete H2 pairs (e=19..36) with GP factorisation.

For each incomplete (z, e): factor z^e+1 completely via gp (through
h1_targeted_ilp.factor_fast), then run the exact cascade with GP successor
factorisations.  Outcomes: EXCLUDED (over-cap demand or K>2), SURVIVOR
(complete cascade, no over-cap), INCOMPLETE (some gp factorisation failed).
"""
import sys
import time
from collections import defaultdict
from fractions import Fraction as F

from h1_targeted_ilp import factor_fast


INCOMPLETE = {
    19: [79, 83, 167, 191, 223, 277, 331, 367, 613, 617, 619, 743, 823, 1231],
    20: [103, 197, 199, 337, 431, 613, 647, 677, 683, 769, 1013, 1123],
    22: [271],
    23: [31, 751, 991],
    24: [409, 443, 797, 859, 1021, 1103, 1109],
    25: [163],
    28: [5, 71, 103, 197, 337, 479, 487, 577, 607, 613, 643, 683, 761, 857, 1013, 1163, 1231, 1259],
    29: [127, 311, 433, 617, 733, 853, 1231, 1237],
    31: [19, 43, 73, 103, 139, 151, 157, 167, 191, 223, 313, 331, 367, 383, 601, 613, 661, 751, 761, 1063],
    32: [41, 53, 59, 101, 149, 157, 163, 179, 199, 227, 229, 239, 293, 317, 337, 359, 367, 379, 401, 409, 467, 487, 509, 541, 571, 607, 617, 641, 709, 787, 829, 839, 883, 907, 967, 983, 991, 1021, 1163, 1201, 1213, 1217, 1223, 1231],
    34: [199, 271],
    36: [337, 503, 761, 1231],
}


def cascade_gp(z, e):
    demand = defaultdict(int)
    for r, ee in factor_fast(z ** e + 1).items():
        if r != 2:
            demand[r] += ee
    seen = set()
    work = [r for r in demand if r != z]
    while work:
        r = work.pop()
        if r in seen:
            continue
        seen.add(r)
        for t, ee in factor_fast(r + 1).items():
            if t == 2:
                continue
            demand[t] += ee
            if t != z and t not in seen:
                work.append(t)
    bad = {p: d for p, d in demand.items() if d > (e if p == z else 1)}
    K = F(z ** e + 1, z ** e)
    for p in demand:
        if p != z:
            K *= F(p + 1, p)
    return bad, K, seen


def main():
    emin = int(sys.argv[1]) if len(sys.argv) > 1 else 19
    emax = int(sys.argv[2]) if len(sys.argv) > 2 else 36
    for e in range(emin, emax + 1):
        if e not in INCOMPLETE:
            continue
        t0 = time.time()
        excluded, survivors, incomplete = [], [], []
        for z in INCOMPLETE[e]:
            try:
                bad, K, forced = cascade_gp(z, e)
            except Exception as exc:
                incomplete.append(z)
                print(f"  incomplete z={z} e={e}: {type(exc).__name__}", flush=True)
                continue
            if bad or K > 2:
                excluded.append((z, bool(bad), K > 2))
            else:
                survivors.append(z)
                print(f"  SURVIVOR z={z} e={e} K={float(K):.6f} forced={sorted(forced)}", flush=True)
        print(f"e={e}: excluded {len(excluded)} {excluded}  survivors {survivors}  "
              f"incomplete {incomplete}  ({time.time()-t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
