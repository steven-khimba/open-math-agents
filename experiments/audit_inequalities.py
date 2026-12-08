#!/usr/bin/env python3
"""Exact audit of the numeric inequalities quoted in the recent notes.

Each entry is a claim copied from a note, checked with exact rational
arithmetic (and rigorous elementary bounds where an exponential appears).
This is the finite part of the width-9 / boundary-3 / replacement arguments
that can be replayed without the full case analysis.
"""

from __future__ import annotations

from fractions import Fraction as F


def check(name: str, claim: bool, detail: str) -> dict:
    return {"name": name, "ok": bool(claim), "detail": detail}


def main() -> None:
    results = []

    # boundary-three note: |R|=3, |T|=0 is impossible, since the abundance
    # of three repeated odd components is at most this product.
    lhs = F(3, 2) * F(10, 9) * F(26, 25) * F(50, 49)
    results.append(check("boundary-three three repeated rows < 2", lhs < 2, str(lhs)))

    # dyadic replacement note.
    results.append(check("120/41 * 5/4 < 4", F(120, 41) * F(5, 4) < 4, str(F(120, 41) * F(5, 4))))
    results.append(
        check(
            "120/41 * 3/2 * 82/75 < 8",
            F(120, 41) * F(3, 2) * F(82, 75) < 8,
            str(F(120, 41) * F(3, 2) * F(82, 75)),
        )
    )
    results.append(
        check(
            "abundance 4 at a=1 has at most three odd rows: 3/2*4/3*6/5*8/7 < 4",
            F(3, 2) * F(4, 3) * F(6, 5) * F(8, 7) < 4,
            str(F(3, 2) * F(4, 3) * F(6, 5) * F(8, 7)),
        )
    )
    results.append(
        check(
            "four repeated bases replacement ratio < 2",
            F(4, 3) * F(6, 5) * F(8, 7) * F(12, 11) < 2,
            str(F(4, 3) * F(6, 5) * F(8, 7) * F(12, 11)),
        )
    )
    # G_*(R) support test: exp(27/325 + 1/702) <= 1/(1 - 27/325 - 1/702)
    c1, c2 = F(27, 325), F(1, 702)
    # e^x <= 1/(1-x) for 0<x<1 (geometric series dominates x^n/n! since
    # n! >= 1).  Check numerically with a rigorous bound on e^x instead:
    # e^x <= sum_{n<=4} x^n/n! + x^5/(5!(1-x/5))
    x = c1 + c2
    partial = 1 + x + x**2 / 2 + x**3 / 6 + x**4 / 24
    tail = x**5 / (120 * (1 - x / 5))
    results.append(check("e^{27/325+1/702} < 82/75", partial + tail < F(82, 75), f"x={x}"))
    results.append(check("27/325+1/702 < 1", x < 1, str(x)))

    # width-9 note: (1-1/(Y+1))^-49 < 1 + 1/(2*10^11), Y = 10^13.
    Y = 10**13
    # (1 - 1/(Y+1))^-49 = ((Y+1)/Y)^49.  Check by binomial lower bound:
    # (1+1/Y)^49 >= 1 + 49/Y, and we need the upper side too.  Use exact
    # integer powers: ((Y+1)/Y)^49 < 1 + 1/(2e11) iff (Y+1)^49 * 2e11 <
    # (2e11 + 1) * Y^49.
    lhs_i = (Y + 1) ** 49 * 2 * 10**11
    rhs_i = (2 * 10**11 + 1) * Y**49
    results.append(check("width-9 49 fixed repeats product bound", lhs_i < rhs_i, "exact integer comparison"))
    # exp(49/Y) <= 1/(1-49/Y)
    results.append(check("49/Y < 1", 49 < Y, "trivial"))

    # per-column note: (7,2): 7^2+1 = 50 = 2*5^2.
    results.append(check("7^2+1 = 2*5^2", 7**2 + 1 == 2 * 5**2, "50"))
    # charge product heuristic: sum 1/r over incidences ~ 25.0 vs 26 observed
    # (not an exact claim; skip).

    # production note: helper product constant
    helper = F(4, 3) * F(6, 5) * F(8, 7) * F(12, 11) * F(14, 13)
    results.append(check("helper product 4/3*6/5*8/7*12/11*14/13 > 2", helper > 2, str(helper)))
    results.append(check("helper product approx 2.148", 2.14 < float(helper) < 2.15, str(float(helper))))

    # boundary-three note, claim (4): for e = 2^s * m (m odd), the eligible
    # indices d | e with e/d odd and d >= 2 number exactly two iff
    # (s >= 1 and m is an odd prime) or (s = 0 and e = l^2 for odd prime l).
    # This is the divisor-count argument: s >= 1 -> count = tau(m);
    # s = 0 -> count = tau(e) - 1.
    from sympy import divisors, factorint
    def eligible(e):
        return [d for d in divisors(e) if (e // d) % 2 == 1 and d >= 2]
    mismatches = []
    for e in range(1, 2001):
        s = 0
        m = e
        while m % 2 == 0:
            m //= 2
            s += 1
        two = len(eligible(e)) == 2
        fac = factorint(e)
        mfac = factorint(m) if m > 1 else {}
        pred = (s >= 1 and len(mfac) == 1 and list(mfac.values()) == [1]) or (
            s == 0 and len(fac) == 1 and list(fac.values()) == [2]
        )
        if two != pred:
            mismatches.append(e)
    results.append(
        check("boundary-three claim (4) eligible-index count", not mismatches, f"e <= 2000, mismatches={mismatches[:5]}")
    )

    for r in results:
        print(f"[{'OK' if r['ok'] else 'FAIL'}] {r['name']}  ({r['detail']})")
    bad = [r for r in results if not r["ok"]]
    if bad:
        raise SystemExit(f"{len(bad)} failed")
    print(f"all {len(results)} exact checks passed")


if __name__ == "__main__":
    main()
