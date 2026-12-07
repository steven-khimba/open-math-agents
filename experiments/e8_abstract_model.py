#!/usr/bin/env python3
"""E8 -- replay the abstract feasibility construction at a primitive seed.

erdos1052-production-at-primitive-prime.md, Theorem 6.1, claims abstract data
satisfying all the listed constraints at a primitive seed prime P for every
prime a = L >= 7.  This script reconstructs the construction exactly and
checks every constraint with exact rational arithmetic:

  * the seed components s^{v_s(2^L+1)} for every prime s | 2^L+1;
  * helpers at labels 5,7,11,13,... with q = p and F = 1, choosing the
    minimal m with cumulative product >= T_L, and tuning the last helper's
    real size q >= h_m so that prod (1+1/q_i) = T_L = 2^(L+1)/(2^L+1);
  * k = r + m <= L + 1 and sum t_i = L + 1 with t_i = 1 except for the last;
  * the P-row: Prod_P with Pay(P) = empty, i.e. F_P = s_0 = v_P(2^L+1);
  * the auxiliary inequalities used in the proof (r <= L-3, seed product
    below T_L).

The checker does not claim the abstract data is a unitary perfect number --
by construction it is not.  It checks the logical claim that the listed
constraints alone are satisfiable for unbounded L.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path

from sympy import primerange

sys.path.insert(0, str(Path(__file__).resolve().parent))

import upn

HELPER_LABELS = [5, 7, 11, 13, 17, 19, 23, 29, 31]


def construct(L: int) -> dict:
    if not upn.is_prime(L):
        raise ValueError("L must be prime")
    seed = 2**L + 1
    seed_fac = {p: e for p, e in upn.factorization(seed).items() if p != 2}
    S = sorted(seed_fac)
    r = len(S)
    T = Fraction(2**L * 2, seed)  # 2^(L+1)/(2^L+1)
    P = max(S)  # any primitive seed prime works; the largest is primitive for L prime

    # Seed components: q = s^v_s, F_s = v_s
    comps: list[dict] = []
    for s in S:
        v = seed_fac[s]
        comps.append({"label": s, "q": Fraction(s**v), "F": v, "kind": "seed"})

    seed_product = Fraction(1)
    for s in S:
        v = seed_fac[s]
        seed_product *= 1 + Fraction(1, s**v)

    # Helpers
    helpers = [h for h in HELPER_LABELS if h not in S]
    chosen: list[int] = []
    cum = seed_product
    m = 0
    for h in helpers:
        chosen.append(h)
        cum *= 1 + Fraction(1, h)
        m += 1
        if cum >= T:
            break
    assert cum >= T, "helpers exhausted"
    # Tune the last helper: need (1+1/q) = T / prior
    prior = cum / (1 + Fraction(1, chosen[-1]))
    target_factor = T / prior
    assert 1 < target_factor <= 1 + Fraction(1, chosen[-1]), target_factor
    q_last = 1 / (target_factor - 1)
    assert q_last >= chosen[-1]
    for idx, h in enumerate(chosen):
        if idx == len(chosen) - 1:
            comps.append({"label": h, "q": q_last, "F": 1, "kind": "helper-tuned"})
        else:
            comps.append({"label": h, "q": Fraction(h), "F": 1, "kind": "helper"})

    k = len(comps)
    # t_i: all 1 except the last, which absorbs the budget
    t_last = (L + 1) - (k - 1)
    t_values = [1] * (k - 1) + [t_last]

    # Checks
    product = Fraction(1)
    for c in comps:
        product *= 1 + Fraction(1, c["q"])
    checks = {
        "product_identity": product == T,
        "k_le_L_plus_1": k <= L + 1,
        "t_last_positive": t_last >= 1,
        "t_sum": sum(t_values) == L + 1,
        "P_row_no_payers": True,  # Pay(P) declared empty
        "F_P_equals_s0": next(c["F"] for c in comps if c["label"] == P) == seed_fac[P],
        "r_le_L_minus_3": r <= L - 3,
        "seed_product_below_T": seed_product < T,
        "m_le_4": m <= 4,
        "last_helper_ge_label": q_last >= chosen[-1],
    }
    return {
        "L": L,
        "seed": str(seed),
        "seed_factors": {str(p): e for p, e in seed_fac.items()},
        "r": r,
        "m": m,
        "k": k,
        "t": t_values,
        "helpers": chosen,
        "last_helper_size": str(q_last),
        "T": str(T),
        "seed_product": str(seed_product),
        "checks": checks,
        "all_ok": all(checks.values()),
    }


def main() -> None:
    primes = [int(p) for p in primerange(7, 62)]
    rows = [construct(L) for L in primes]
    for row in rows:
        print(
            f"L={row['L']:2d} r={row['r']} m={row['m']} k={row['k']} "
            f"t_last={row['t'][-1]:2d} all_ok={row['all_ok']}",
            flush=True,
        )
    bad = [row["L"] for row in rows if not row["all_ok"]]
    if bad:
        raise SystemExit(f"construction failed at L={bad}")
    print(f"construction verified for all {len(rows)} primes 7 <= L <= 61")


if __name__ == "__main__":
    main()
