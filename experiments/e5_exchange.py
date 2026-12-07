#!/usr/bin/env python3
"""E5 -- local moves and exchanges around the five known solutions.

Two exact experiments:

1. **Exchange search.**  For every pair of known solutions (N1, N2),
   enumerate odd/even component blocks X, Y with |X|, |Y| <= 3 and equal
   unitary abundance A(X) = A(Y).  When Y is coprime to N1/X the hybrid
   N' = (N1/X) * Y is a legitimate replacement; test whether it is unitary
   perfect.  This is the exact version of the "two-row exchange" replay
   mentioned in the project README.

2. **Local moves.**  For each known N, replace one component p^e by p^e'
   (e' <= 30), and add one new prime power q^f (q <= 200, f <= 6), and test
   the result exactly.  This probes whether the known solutions sit in any
   one-move family.

Nothing here is a search over all n; it is a bounded local neighbourhood
of the known examples.
"""

from __future__ import annotations

import itertools
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import upn


def block_abundance(components: tuple[tuple[int, int], ...]) -> Fraction:
    num = 1
    den = 1
    for p, e in components:
        num *= p**e + 1
        den *= p**e
    return Fraction(num, den)


def block_value(components: tuple[tuple[int, int], ...]) -> int:
    v = 1
    for p, e in components:
        v *= p**e
    return v


def exchange_search(max_block: int = 3) -> list[dict]:
    sols = list(upn.KNOWN_UPNS)
    hits: list[dict] = []
    seen_hybrids: set[int] = set()
    for i, j in itertools.permutations(range(len(sols)), 2):
        N1, N2 = sols[i], sols[j]
        c1 = upn.prime_power_components(N1)
        c2 = upn.prime_power_components(N2)
        blocks2: dict[Fraction, list[tuple[tuple[int, int], ...]]] = {}
        for k in range(1, max_block + 1):
            for Y in itertools.combinations(c2, k):
                blocks2.setdefault(block_abundance(Y), []).append(Y)
        for k in range(1, max_block + 1):
            for X in itertools.combinations(c1, k):
                ax = block_abundance(X)
                for Y in blocks2.get(ax, []):
                    if Y == X:
                        continue
                    rest = N1 // block_value(X)
                    yval = block_value(Y)
                    # unitary replacement: Y coprime to the rest
                    g = rest
                    for p, _ in Y:
                        if g % p == 0:
                            break
                    else:
                        hybrid = rest * yval
                        if hybrid in seen_hybrids:
                            continue
                        seen_hybrids.add(hybrid)
                        cert = upn.check(hybrid)
                        hits.append(
                            {
                                "from": str(N1),
                                "to": str(N2),
                                "X": [[p, e] for p, e in X],
                                "Y": [[p, e] for p, e in Y],
                                "hybrid": str(hybrid),
                                "unitary_perfect": cert["ok"],
                            }
                        )
    return hits


def local_moves() -> list[dict]:
    hits: list[dict] = []
    for N in upn.KNOWN_UPNS:
        comps = upn.prime_power_components(N)
        sigma = upn.unitary_sigma(N)
        # exponent moves
        for p, e in comps:
            for e2 in range(1, 31):
                if e2 == e:
                    continue
                N2 = N // (p**e) * (p**e2)
                if upn.unitary_sigma(N2) == 2 * N2:
                    hits.append({"kind": "exponent", "base": str(N), "move": f"{p}^{e}->{p}^{e2}", "result": str(N2)})
        # add one prime power
        for q in upn.primes_up_to(200):
            if q == 2 or N % q == 0:
                continue
            for f in range(1, 7):
                N2 = N * q**f
                if upn.unitary_sigma(N2) == 2 * N2:
                    hits.append({"kind": "add", "base": str(N), "move": f"+{q}^{f}", "result": str(N2)})
    return hits


def main() -> None:
    out = Path(__file__).resolve().parent / "reports" / "e5-exchange.json"
    t = time.time()
    exchanges = exchange_search()
    moves = local_moves()
    report = {
        "experiment": "E5-exchange",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_seconds": round(time.time() - t, 2),
        "exchanges": exchanges,
        "local_moves": moves,
        "exchange_upn_count": sum(1 for h in exchanges if h["unitary_perfect"]),
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2))
    interesting = [h for h in exchanges if h["unitary_perfect"]]
    print(f"exchanges tested: {len(exchanges)}, hybrid unitary perfect: {len(interesting)}")
    for h in interesting[:20]:
        print(f"  {h['X']} -> {h['Y']} gives {h['hybrid'][:50]}")
    print(f"local moves producing UPN: {len(moves)}")
    for m in moves[:20]:
        print(f"  {m}")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
