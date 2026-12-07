"""Independent brute-force cross-check of the binary ILP.

The ILP uses CP-SAT.  To validate it we implement a separate depth-first
search with the same exact equations but no solver: assign an exponent
(0 or p^k <= B) to each prime of the closure, prune with per-row interval
bounds, and collect every complete assignment whose valuations match.
For small boxes this is fast, and agreement with the ILP is a real check on
the encoding, the closure and the solver.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ilp
import upn


def brute_force(a: int, bound: int) -> list[list[tuple[int, int]]]:
    """Return all selections of components satisfying the exact equations."""
    inst = ilp.build_instance(a=a, bound=bound)
    if inst.immediate_exclusion is not None:
        return []

    primes = inst.rows
    n = len(primes)

    # options[p] = [(valuation vector, dyadic cost, component or None)]
    options: dict[int, list[tuple[tuple[int, ...], int, tuple[int, int] | None]]] = {}
    for p in primes:
        opts = [((0,) * n, 0, None)]
        e = 1
        while p**e <= bound:
            comp = (p, e)
            vec = tuple(inst.coeffs[q].get(comp, 0) for q in primes)
            opts.append((vec, upn.dyadic_cost(comp), comp))
            e += 1
        options[p] = opts

    rhs = [inst.rhs[q] for q in primes]
    target_t = a + 1

    suffix_min = [[0] * n for _ in range(n + 1)]
    suffix_max = [[0] * n for _ in range(n + 1)]
    suffix_tmin = [0] * (n + 1)
    suffix_tmax = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        opts = options[primes[i]]
        for j in range(n):
            suffix_min[i][j] = suffix_min[i + 1][j] + min(v[j] for v, _, _ in opts)
            suffix_max[i][j] = suffix_max[i + 1][j] + max(v[j] for v, _, _ in opts)
        suffix_tmin[i] = suffix_tmin[i + 1] + min(t for _, t, _ in opts)
        suffix_tmax[i] = suffix_tmax[i + 1] + max(t for _, t, _ in opts)

    solutions: list[list[tuple[int, int]]] = []
    chosen: list[tuple[int, int]] = []
    current = [0] * n
    current_t = [0]

    def feasible(i: int) -> bool:
        if not (current_t[0] + suffix_tmin[i] <= target_t <= current_t[0] + suffix_tmax[i]):
            return False
        for j in range(n):
            lo = current[j] + suffix_min[i][j]
            hi = current[j] + suffix_max[i][j]
            if not (lo <= rhs[j] <= hi):
                return False
        return True

    def dfs(i: int) -> None:
        if i == n:
            if current == rhs and current_t[0] == target_t:
                solutions.append(sorted(chosen))
            return
        for vec, tval, comp in options[primes[i]]:
            for j in range(n):
                current[j] += vec[j]
            current_t[0] += tval
            if comp is not None:
                chosen.append(comp)
            if feasible(i + 1):
                dfs(i + 1)
            if comp is not None:
                chosen.pop()
            current_t[0] -= tval
            for j in range(n):
                current[j] -= vec[j]

    dfs(0)
    return solutions


def main() -> None:
    mismatches = 0
    for a in range(1, 11):
        B = 100
        bf = brute_force(a, B)
        inst = ilp.build_instance(a=a, bound=B)
        ilp_sols = ilp.solve(inst, time_limit=60, workers=4, max_solutions=1000)
        bf_set = {tuple(s) for s in bf}
        ilp_set = {tuple(s) for s in ilp_sols}
        status = "AGREE" if bf_set == ilp_set else "MISMATCH"
        if status == "MISMATCH":
            mismatches += 1
            print("  brute:", sorted(bf_set)[:5])
            print("  ilp:  ", sorted(ilp_set)[:5])
        print(f"a={a:2d} B={B} brute={len(bf_set)} ilp={len(ilp_set)} {status}")
    if mismatches:
        raise SystemExit(f"{mismatches} mismatch(es)")
    print("all boxes agree")


if __name__ == "__main__":
    main()
