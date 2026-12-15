#!/usr/bin/env python3
"""Experiment 01: weighted low-multiplicity mass with shared capacities.

This script is deliberately diagnostic rather than a proof search.  It runs
the low-valuation (1 or 2) odd successor edges through multiple generations,
but charges all edges entering the same prime q against the *single* physical
capacity e_q.  This prevents the usual double-counting of a receiver reached
from several rows.

Two exact data sets are used:

* the five known unitary-perfect numbers; and
* every saved H2 survivor through exponent 18, plus the separately known
  survivor 3^19.

Run from the repository root:

    python3 -B ten/01_low_mass.py | tee ten/01_low_mass.log
"""

from __future__ import annotations

import json
import math
import sys
from collections import defaultdict, deque
from functools import reduce
from operator import mul
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))

import upn  # noqa: E402
from OpenAIMultiplicity import (  # noqa: E402
    successor_low_multiplicity_certified,
)
from h2_cascade import cascade_general  # noqa: E402
from openai_multiplicity_graph import SAVED_H2_SURVIVORS  # noqa: E402


def odd_edges(base: int, exponent: int) -> dict[int, int]:
    """Exact odd-prime factorisation of base^exponent + 1."""
    return upn.successor_odd_factors((base, exponent))


def mass(valuations: dict[int, int]) -> float:
    """Natural-log mass of an exact prime valuation vector."""
    return math.fsum(e * math.log(p) for p, e in valuations.items())


def rounded(x: float) -> float:
    return round(x, 12)


def encoded_integer(valuations: dict[int, int]) -> int:
    """The exact integer represented by a prime valuation vector."""
    return reduce(mul, (p**e for p, e in valuations.items()), 1)


def analyse_case(
    *,
    name: str,
    kind: str,
    components: dict[int, int],
    roots: Iterable[int],
) -> dict:
    """Traverse low odd edges and enforce exact shared receiver capacity."""
    components = dict(sorted(components.items()))
    roots = tuple(sorted(set(roots)))
    if any(p not in components for p in roots):
        raise AssertionError(f"{name}: root outside component ledger")

    edges = {
        p: odd_edges(p, e)
        for p, e in components.items()
    }
    low_edges = {
        p: {q: v for q, v in row.items() if v <= 2}
        for p, row in edges.items()
    }

    generation: dict[int, int] = {p: 0 for p in roots}
    queue = deque(roots)
    processed: set[int] = set()
    selected_load: defaultdict[int, int] = defaultdict(int)
    generation_mass: defaultdict[int, float] = defaultdict(float)
    selected_rows: list[dict] = []
    missing_targets: set[int] = set()

    while queue:
        p = queue.popleft()
        if p in processed:
            continue
        processed.add(p)
        g = generation[p]
        for q, v in sorted(low_edges[p].items()):
            selected_load[q] += v
            edge_mass = v * math.log(q)
            generation_mass[g] += edge_mass
            selected_rows.append(
                {"generation": g, "source": p, "target": q, "valuation": v}
            )
            if q not in components:
                missing_targets.add(q)
            elif q not in generation:
                generation[q] = g + 1
                queue.append(q)

    # Odd receiver capacities are the exact component exponents.  A selected
    # incoming load must never exceed them, even when multiple rows share q.
    odd_capacities = {p: e for p, e in components.items() if p != 2}
    overload = {
        q: selected_load[q] - cap
        for q, cap in odd_capacities.items()
        if selected_load[q] > cap
    }
    if overload:
        raise AssertionError(f"{name}: shared receiver overload {overload}")
    if missing_targets:
        raise AssertionError(f"{name}: odd closure has missing targets {missing_targets}")

    deficits = {
        q: cap - selected_load.get(q, 0)
        for q, cap in odd_capacities.items()
        if cap > selected_load.get(q, 0)
    }
    used = dict(sorted(selected_load.items()))
    used_integer = encoded_integer(used)
    capacity_integer = encoded_integer(odd_capacities)
    deficit_integer = encoded_integer(deficits)
    if used_integer * deficit_integer != capacity_integer:
        raise AssertionError(f"{name}: exact multiplicative capacity identity failed")
    total_selected_mass = mass(used)
    capacity_mass = mass(odd_capacities)
    deficit_mass = mass(deficits)
    # This identity is exact before logs, prime by prime.  The tolerance only
    # checks the floating rendering of the weighted equality.
    if not math.isclose(
        total_selected_mass + deficit_mass,
        capacity_mass,
        rel_tol=1e-13,
        abs_tol=1e-13,
    ):
        raise AssertionError(f"{name}: weighted capacity identity failed")

    initial_mass = generation_mass.get(0, 0.0)
    max_generation = max(generation.values(), default=-1)
    empirical_low_roots = [
        p for p in roots if low_edges[p]
    ]
    certified_roots = [
        p
        for p in roots
        if successor_low_multiplicity_certified(p, components[p]) and low_edges[p]
    ]
    all_component_odd_edges_low = all(edges[p] == low_edges[p] for p in components)
    boundary_deficit_is_external = (
        set(processed) == set(components) and all_component_odd_edges_low
    )

    return {
        "name": name,
        "kind": kind,
        "components": components,
        "roots": list(roots),
        "empirical_low_roots": empirical_low_roots,
        "full_successor_certified_roots": certified_roots,
        "processed_sources": sorted(processed),
        "source_generations": dict(sorted(generation.items())),
        "max_generation": max_generation,
        "selected_edges": selected_rows,
        "selected_load": used,
        "receiver_capacity": odd_capacities,
        "deficit": deficits,
        "selected_product": used_integer,
        "receiver_capacity_product": capacity_integer,
        "deficit_product": deficit_integer,
        "all_component_odd_edges_low": all_component_odd_edges_low,
        "boundary_deficit_is_external": boundary_deficit_is_external,
        "generation_log_mass": {
            str(g): rounded(generation_mass[g])
            for g in sorted(generation_mass)
        },
        "initial_log_mass": rounded(initial_mass),
        "selected_log_mass": rounded(total_selected_mass),
        "capacity_log_mass": rounded(capacity_mass),
        "deficit_log_mass": rounded(deficit_mass),
        "multigeneration_ratio": (
            None if initial_mass == 0 else rounded(total_selected_mass / initial_mass)
        ),
        "capacity_identity_ok": True,
    }


def known_cases() -> list[dict]:
    out = []
    for n in upn.KNOWN_UPNS:
        components = upn.factorization(n)
        # Structural high-power roots.  Exponent >= 4 is exactly the range in
        # which the new full-successor theorem applies without exceptions.
        roots = [p for p, e in components.items() if e >= 4]
        out.append(
            analyse_case(
                name=f"known-UPN-{n}",
                kind="known-closed-graph",
                components=components,
                roots=roots,
            )
        )
    return out


def h2_case(base: int, exponent: int) -> dict:
    bad, demand, forced = cascade_general(base, exponent)
    if bad:
        raise AssertionError(f"({base},{exponent}) is not an H2 survivor: {bad}")
    components = {base: exponent}
    components.update({p: 1 for p in forced})

    # Reconstruct the cascade demand independently from the component rows.
    reconstructed: defaultdict[int, int] = defaultdict(int)
    for p, e in components.items():
        for q, v in odd_edges(p, e).items():
            reconstructed[q] += v
    if dict(sorted(reconstructed.items())) != dict(sorted(demand.items())):
        raise AssertionError(f"({base},{exponent}): demand reconstruction failed")

    row = analyse_case(
        name=f"H2-{base}^{exponent}",
        kind="unique-repeated-H2-cascade",
        components=components,
        roots=[base],
    )
    row["cascade_demand"] = dict(sorted(demand.items()))
    row["forced_count"] = len(forced)
    return row


def h2_cases() -> list[dict]:
    pairs = [
        (base, exponent)
        for exponent, bases in sorted(SAVED_H2_SURVIVORS.items())
        for base in bases
    ]
    pairs.append((3, 19))
    return [h2_case(base, exponent) for base, exponent in pairs]


def concise(row: dict) -> str:
    deficit = ",".join(f"{p}^{e}" for p, e in row["deficit"].items()) or "1"
    cert = ",".join(map(str, row["full_successor_certified_roots"])) or "-"
    ratio = row["multigeneration_ratio"]
    ratio_text = "-" if ratio is None else f"{ratio:.6f}"
    external = "yes" if row["boundary_deficit_is_external"] else "no"
    return (
        f"{row['name']}: roots={row['roots']} cert={cert} "
        f"sources={len(row['processed_sources'])} generations={row['max_generation']} "
        f"mass-ratio={ratio_text} deficit={deficit} external={external}"
    )


def main() -> None:
    cases = known_cases() + h2_cases()
    print("EXPERIMENT 01: LOW-MULTIPLICITY LOG MASS, EXACT SHARED CAPACITY")
    print("log base: e; selected edges: odd valuations 1 or 2")
    print()
    for row in cases:
        print(concise(row))
    print()
    print("JSON")
    print(json.dumps({"cases": cases}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
