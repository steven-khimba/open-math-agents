#!/usr/bin/env python3
"""E1c -- the K=3 saturated (2,1) coupled system: bounded search.

Setting (boundary-three note, equations (12)-(19)): R = {p, q} repeated,
|T| = 1, and saturation at p gives

    (13)  2^a + 1 = p^h0 q^j0,          h0 + j0 > 0,
    (14)  q^f + 1 = 2^c p^A,            A > 0,
    (15)  ord_q(p) = 2d for an eligible d | e, e/d odd, d >= 2,
    (16)  f = 2^t (t >= 1) or f = L odd prime,
    (17)  ord_p(q) = 2f and p = 1 (mod 2f),
    (18)  q^f + 1 = 2 p^A                     if f = 2^t,
    (19)  q + 1 = 2^c, (q^L+1)/(q+1) = p^A     if f = L,
    (16') e < 3 H p^H / q, H = e - v_p(p^e + 1).

This script searches the case h0, j0 >= 1 (both repeated bases are seed
primes) for a <= A_MAX, with f, e bounded.  For every surviving tuple it
runs the exact support-closure check of e1_k3.closure_check, which is a
rigorous local exclusion.  Everything is bounded and reported as such.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import upn
from e1_k3 import closure_check


def multiplicative_order(q: int, p: int, cap: int | None = None) -> int | None:
    """Return ord_p(q) for prime p, or None if it exceeds the cap."""
    if p == 2 or q % p == 0:
        return None
    x = q % p
    o = 1
    while x != 1:
        x = (x * q) % p
        o += 1
        if cap is not None and o > cap:
            return None
        if o > p:
            return None
    return o


def is_prime_power_of(M: int, base: int) -> int | None:
    """Return A if M = base^A with A >= 1, else None."""
    if M == 1 or base < 2:
        return None
    A = 0
    while M % base == 0:
        M //= base
        A += 1
    return A if M == 1 and A >= 1 else None


def candidate_f(e_max: int, f_max: int):
    """f = 2^t or an odd prime, up to f_max."""
    t = 1
    while 2**t <= f_max:
        yield 2**t
        t += 1
    for L in upn.primes_up_to(f_max):
        if L % 2 == 1 and L >= 3:
            yield L


def search(a_max: int, e_max: int, f_max: int, pow_limit_bits: int) -> dict:
    report = {"experiment": "E1c-two-repeats", "a_max": a_max, "e_max": e_max,
              "f_max": f_max, "cases": [], "survivors": []}
    for a in range(1, a_max + 1):
        seed = 2**a + 1
        seed_fac = {p: v for p, v in upn.factorization(seed).items() if p != 2}
        primes = sorted(seed_fac)
        for p in primes:
            for q in primes:
                if p == q:
                    continue
                for f in candidate_f(e_max, f_max):
                    if q.bit_length() * f > pow_limit_bits:
                        continue
                    qf = q**f + 1
                    c = 0
                    while qf % 2 == 0:
                        qf //= 2
                        c += 1
                    A = is_prime_power_of(qf, p)
                    if A is None:
                        continue
                    if f & (f - 1) == 0:  # f = 2^t
                        if c != 1:
                            continue
                    else:  # f = L odd prime
                        if upn.odd_part(q + 1) != 1:
                            continue
                    if multiplicative_order(q, p) != 2 * f:
                        continue
                    if (p - 1) % (2 * f) != 0:
                        continue
                    # (15): ord_q(p) = 2d with d eligible for some e
                    d2 = multiplicative_order(p, q)
                    if d2 is None or d2 % 2 != 0:
                        continue
                    d = d2 // 2
                    if d < 2:
                        continue
                    # e must satisfy d | e, e/d odd, and the K=3 inequality
                    survivors = []
                    for e in range(d, e_max + 1, 2 * d):  # e/d odd
                        vpp = upn.valuation(p**e + 1, p)
                        H = e - vpp
                        if H <= 0:
                            continue
                        # e < 3 H p^H / q  (exact rational comparison)
                        if e * q < 3 * H * p**H:
                            survivors.append({"e": e, "H": H})
                    if survivors:
                        for s in survivors[:5]:
                            res = closure_check(a, {p: s["e"], q: f}, seed_fac)
                            entry = {"a": a, "p": p, "q": q, "f": f, "e": s["e"],
                                     "H": s["H"], "A": A, "c": c,
                                     "closure_ok": res["ok"],
                                     "closure_reason": res.get("reason", ""),
                                     "terminal_count": res.get("terminal_count")}
                            report["cases"].append(entry)
                            if res["ok"]:
                                report["survivors"].append(entry)
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--a-max", type=int, default=60)
    parser.add_argument("--e-max", type=int, default=60)
    parser.add_argument("--f-max", type=int, default=60)
    parser.add_argument("--pow-limit-bits", type=int, default=3000)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent / "reports" / "e1c-two-repeats.json",
    )
    args = parser.parse_args()
    t = time.time()
    report = search(args.a_max, args.e_max, args.f_max, args.pow_limit_bits)
    report["elapsed_seconds"] = round(time.time() - t, 1)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, default=str))
    print(f"surviving tuples after all local checks: {len(report['survivors'])}")
    for s in report["survivors"][:20]:
        print("  ", s)
    print(f"cases passing the equations before closure: {len(report['cases'])}")
    for s in report["cases"][:10]:
        print("  ", s)
    print(f"elapsed {report['elapsed_seconds']}s, wrote {args.out}")


if __name__ == "__main__":
    main()
