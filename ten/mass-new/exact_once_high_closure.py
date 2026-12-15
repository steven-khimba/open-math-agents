#!/usr/bin/env python3
"""Audit the exact-once high-seed closure cut on the known UPNs.

This is a finite control for the cut identity in README.md.  It does not
test the asymptotic abc input used to prove that the selected root product
has a-o(a) logarithmic mass.
"""

from __future__ import annotations

import json
import math
import sys
from collections import Counter, deque
from pathlib import Path

EXPERIMENTS = Path(__file__).resolve().parents[2] / "experiments"
sys.path.insert(0, str(EXPERIMENTS))

import upn  # noqa: E402


def product(values):
    result = 1
    for value in values:
        result *= value
    return result


def audit(number: int, row_threshold_override: int | None = None) -> dict:
    components = upn.factorization(number)
    a = components[2]
    edges = {
        p: upn.factorization(p**e + 1)
        for p, e in sorted(components.items())
    }
    threshold = max(2, int(2 ** math.sqrt(math.log2(max(a, 2)))))
    row_threshold = (
        threshold * threshold
        if row_threshold_override is None else row_threshold_override
    )

    selected = {
        q for q, valuation in edges[2].items()
        if q != 2 and valuation == 1 and a % q != 0 and q > threshold
    }
    simple_roots = {q for q in selected if components[q] == 1}
    repeated_roots = selected - simple_roots

    # Complete simple forest below the selected simple roots, stopped at
    # the first repeated row on each branch.
    forest: set[int] = set()
    queue = deque(sorted(simple_roots))
    repeated_output: Counter[int] = Counter()
    while queue:
        p = queue.popleft()
        if p in forest:
            continue
        assert components[p] == 1
        forest.add(p)
        for q, valuation in edges[p].items():
            if q == 2:
                continue
            if components[q] == 1:
                queue.append(q)
            else:
                repeated_output[q] += valuation

    low_repeated = {
        q for q, e in components.items()
        if q != 2 and e >= 2 and q**e <= row_threshold
    }
    direct_low = Counter({q: 1 for q in repeated_roots if q in low_repeated})
    high_funding: Counter[int] = Counter({
        q: 1 for q in repeated_roots if q not in low_repeated
    })
    for q, valuation in repeated_output.items():
        if q not in low_repeated:
            high_funding[q] += valuation

    # Fixed point following every odd recipient, stopping only at low
    # repeated rows.
    closure: set[int] = set()
    queue = deque(sorted(high_funding))
    while queue:
        p = queue.popleft()
        if p in closure:
            continue
        assert p not in forest
        closure.add(p)
        for q in edges[p]:
            if q == 2 or q in low_repeated:
                continue
            queue.append(q)

    low_output: Counter[int] = Counter()
    for p in closure:
        for q, valuation in edges[p].items():
            if q in low_repeated:
                low_output[q] += valuation

    low_from_forest = Counter({
        q: valuation for q, valuation in repeated_output.items()
        if q in low_repeated
    })
    for q in low_repeated:
        assert (
            direct_low[q] + low_from_forest[q] + low_output[q]
            <= components[q]
        )

    forest_cost = sum(upn.valuation(p + 1, 2) for p in forest)
    closure_cost = sum(
        upn.valuation(p ** components[p] + 1, 2) for p in closure
    )
    selected_product = product(selected)
    low_capacity = product(q ** components[q] for q in low_repeated)
    # Exact integer form of C_F+C_U > log_2(R)-log_2(K_X).
    assert 2 ** (forest_cost + closure_cost) * low_capacity > selected_product

    total_odd_cost = sum(
        upn.valuation(p**e + 1, 2)
        for p, e in components.items() if p != 2
    )
    assert total_odd_cost == a + 1
    return {
        "number": number,
        "a": a,
        "threshold_Y": threshold,
        "row_threshold_X": row_threshold,
        "selected_exact_once_roots": sorted(selected),
        "simple_forest": sorted(forest),
        "high_closure": sorted(closure),
        "low_repeated_rows": sorted(low_repeated),
        "direct_low_load": dict(sorted(direct_low.items())),
        "forest_low_load": dict(sorted(low_from_forest.items())),
        "closure_low_load": dict(sorted(low_output.items())),
        "selected_log2_mass": round(math.log2(selected_product), 9),
        "selected_cost": forest_cost + closure_cost,
        "complement_cost": total_odd_cost - forest_cost - closure_cost,
        "exact_cut_check": {
            "lhs_2powC_times_low_capacity": (
                2 ** (forest_cost + closure_cost) * low_capacity
            ),
            "rhs_selected_root_product": selected_product,
        },
    }


if __name__ == "__main__":
    print(json.dumps({
        "theorem_threshold_controls": [audit(n) for n in upn.KNOWN_UPNS],
        "explicit_low_column_controls": [
            audit(90, row_threshold_override=9),
            audit(upn.KNOWN_UPNS[-1], row_threshold_override=625),
        ],
    }, indent=2))
