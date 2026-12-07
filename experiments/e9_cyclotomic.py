#!/usr/bin/env python3
"""E9 -- the exponential equations left by the K=3 saturated (2,1) shape.

These are equations (18) and (19) of the boundary-three note, in the shape
with two repeated bases and one terminal.  Two families:

  (F)  Q^(2^s) + 1 = 2 P^A,
  (O)  (Q^L + 1) / (Q + 1) = P^A,   L an odd prime,

with Q, P odd primes and A >= 1.

No factorisation is needed for the scan: the odd part M of the left side is
computed exactly as a big integer, and we test whether M = P^A by trying
every exponent A with an exact integer A-th root and an exact primality test
on the root.  That test is complete for the scanned range.

Necessary conditions used for pruning:
  * (F) Zsigmondy at 2^(s+1) gives P = 1 mod 2^(s+1);
  * (O) Zsigmondy at 2L gives P = 1 mod 2L;
  * (O) Q + 1 must be a power of two when the quotient is a prime power
    (proved in the boundary note, equation (19)).

The scan is bounded by SCAN_BITS (total bit length of the left side) and
Q_MAX; it is a verified finite range, not a proof of the general case.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from sympy import integer_nthroot, primerange

sys.path.insert(0, str(Path(__file__).resolve().parent))

import upn


def perfect_prime_power(M: int) -> tuple[int, int] | None:
    """Return (P, A) with M = P^A, P prime, A >= 2, or None.

    A=1 is handled by the caller's primality test.
    """
    if M < 4:
        return None
    max_A = M.bit_length()
    for A in range(2, max_A + 1):
        root, exact = integer_nthroot(M, A)
        if not exact:
            continue
        if root >= 2 and upn.is_prime(root):
            return int(root), A
    return None


def check_form(M: int) -> tuple[str, int, int] | None:
    """Classify M as P^A with P prime.  Returns ('prime'|'power', P, A)."""
    if M < 3:
        return None
    if upn.is_prime(M):
        return ("prime", int(M), 1)
    pp = perfect_prime_power(M)
    if pp is not None:
        return ("power", pp[0], pp[1])
    return None


def scan_family(primes: list[int], s_max: int, scan_bits: int) -> dict:
    """Scan Q^(2^s) + 1 = 2 P^A."""
    out = {"family": "Q^(2^s)+1=2P^A", "hits": [], "checked": 0, "skipped_bits": 0}
    for Q in primes:
        for s in range(1, s_max + 1):
            if Q.bit_length() * 2**s > scan_bits:
                out["skipped_bits"] += 1
                continue
            M = (Q ** (2**s) + 1) // 2
            out["checked"] += 1
            cls = check_form(M)
            if cls is not None:
                kind, P, A = cls
                # Zsigmondy: P must be the primitive prime, P = 1 mod 2^(s+1).
                out["hits"].append(
                    {
                        "Q": Q,
                        "s": s,
                        "P": str(P),
                        "A": A,
                        "kind": kind,
                        "P_mod_2_pow": str(P % (2 ** (s + 1))),
                        "zsigmondy_congruence": P % (2 ** (s + 1)) == 1,
                        "Q_pow_2s_plus_1": str(Q ** (2**s) + 1),
                    }
                )
    return out


def scan_odd_family(primes: list[int], L_max: int, scan_bits: int) -> dict:
    """Scan (Q^L + 1)/(Q + 1) = P^A for odd prime L."""
    out = {"family": "(Q^L+1)/(Q+1)=P^A", "hits": [], "checked": 0, "skipped_bits": 0}
    for Q in primes:
        for L in primerange(3, L_max + 1):
            if Q.bit_length() * L > scan_bits:
                out["skipped_bits"] += 1
                continue
            M = (Q**L + 1) // (Q + 1)
            out["checked"] += 1
            cls = check_form(M)
            if cls is not None:
                kind, P, A = cls
                out["hits"].append(
                    {
                        "Q": Q,
                        "L": int(L),
                        "P": str(P),
                        "A": A,
                        "kind": kind,
                        "Q_plus_1_power_of_2": upn.odd_part(Q + 1) == 1,
                        "P_mod_2L": str(P % (2 * L)),
                        "zsigmondy_congruence": P % (2 * L) == 1,
                    }
                )
    return out


def verify_hit(hit: dict) -> bool:
    """Re-check a hit with exact arithmetic in its original form."""
    if "s" in hit:
        Q, s, P, A = hit["Q"], hit["s"], int(hit["P"]), hit["A"]
        return Q ** (2**s) + 1 == 2 * P**A
    Q, L, P, A = hit["Q"], hit["L"], int(hit["P"]), hit["A"]
    return Q**L + 1 == (Q + 1) * P**A


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--q-max", type=int, default=400)
    parser.add_argument("--s-max", type=int, default=24)
    parser.add_argument("--l-max", type=int, default=97)
    parser.add_argument("--scan-bits", type=int, default=20000)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent / "reports" / "e9-cyclotomic.json",
    )
    args = parser.parse_args()

    primes = [int(p) for p in primerange(3, args.q_max + 1)]
    report = {
        "experiment": "E9-cyclotomic-equations",
        "q_max": args.q_max,
        "s_max": args.s_max,
        "l_max": args.l_max,
        "scan_bits": args.scan_bits,
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    report["even_exponent_family"] = scan_family(primes, args.s_max, args.scan_bits)
    report["odd_prime_family"] = scan_odd_family(primes, args.l_max, args.scan_bits)

    all_hits = report["even_exponent_family"]["hits"] + report["odd_prime_family"]["hits"]
    report["all_hits_verified"] = all(verify_hit(h) for h in all_hits)

    for name in ("even_exponent_family", "odd_prime_family"):
        fam = report[name]
        print(f"{fam['family']}: checked={fam['checked']} skipped={fam['skipped_bits']} hits={len(fam['hits'])}")
        for h in fam["hits"]:
            print(f"   {h}")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2))
    print(f"all hits verified: {report['all_hits_verified']}")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
