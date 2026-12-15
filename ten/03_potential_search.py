#!/usr/bin/env python3
"""Experiment 03: search for a local potential on #1052 supplier graphs.

The optimisation deliberately gives every concrete vertex its own free
potential.  Failure in this enlarged class rules out every affine formula in
the advertised local features.  A second LP measures the recharge needed at
the sole repeated vertex of an abstract cycle.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from math import log2
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))
import upn  # noqa: E402


@dataclass(frozen=True)
class Edge:
    source: int
    target: int
    multiplicity: int


def graph(number: int) -> tuple[dict[int, int], list[Edge]]:
    factors = upn.factorization(number)
    edges: list[Edge] = []
    for source, exponent in sorted(factors.items()):
        for target, multiplicity in sorted(upn.factorization(source**exponent + 1).items()):
            if target in factors:
                edges.append(Edge(source, target, multiplicity))
    return factors, edges


def odd_cycles(vertices: list[int], edges: list[Edge], low_only: bool) -> list[tuple[int, ...]]:
    adjacency: dict[int, list[int]] = defaultdict(list)
    for edge in edges:
        if edge.source != 2 and edge.target != 2 and (not low_only or edge.multiplicity <= 2):
            adjacency[edge.source].append(edge.target)
    found: set[tuple[int, ...]] = set()

    def canonical(cycle: list[int]) -> tuple[int, ...]:
        turns = [tuple(cycle[i:] + cycle[:i]) for i in range(len(cycle))]
        return min(turns)

    def visit(start: int, current: int, path: list[int], used: set[int]) -> None:
        for nxt in adjacency[current]:
            if nxt == start:
                found.add(canonical(path.copy()))
            elif nxt not in used and len(path) < len(vertices):
                visit(start, nxt, path + [nxt], used | {nxt})

    for start in vertices:
        visit(start, start, [start], {start})
    return sorted(found)


def maximum_margin(vertices: list[int], edges: list[Edge], low_only: bool) -> float:
    """Maximise delta with phi(v)-phi(u)>=delta and -1<=phi<=1."""
    odd = sorted(v for v in vertices if v != 2)
    index = {v: i for i, v in enumerate(odd)}
    inequalities = []
    rhs = []
    for edge in edges:
        if edge.source == 2 or edge.target == 2 or (low_only and edge.multiplicity > 2):
            continue
        row = np.zeros(len(odd) + 1)
        row[index[edge.source]] = 1
        row[index[edge.target]] = -1
        row[-1] = 1
        inequalities.append(row)
        rhs.append(0.0)
    if not inequalities:
        return 2.0
    objective = np.zeros(len(odd) + 1)
    objective[-1] = -1
    result = linprog(
        objective,
        A_ub=np.asarray(inequalities),
        b_ub=np.asarray(rhs),
        bounds=[(-1, 1)] * len(odd) + [(None, None)],
        method="highs",
    )
    assert result.success, result.message
    return float(result.x[-1])


def recharge_for_cycle(length: int) -> float:
    """Minimum recharge at the only repeated source for unit edge margin."""
    # Variables are phi_0,...,phi_(length-1),R.  Edge 0->1 gets R;
    # every other edge, including the return to 0, is from a simple source.
    objective = np.zeros(length + 1)
    objective[-1] = 1
    rows = []
    rhs = []
    for source in range(length):
        target = (source + 1) % length
        row = np.zeros(length + 1)
        row[source] = 1
        row[target] = -1
        if source == 0:
            row[-1] = -1
        rows.append(row)
        rhs.append(-1.0)
    equality = np.zeros((1, length + 1))
    equality[0, 0] = 1
    result = linprog(
        objective,
        A_ub=np.asarray(rows),
        b_ub=np.asarray(rhs),
        A_eq=equality,
        b_eq=np.zeros(1),
        bounds=[(None, None)] * length + [(0, None)],
        method="highs",
    )
    assert result.success, result.message
    return float(result.x[-1])


def conservation_audit(number: int, factors: dict[int, int], edges: list[Edge]) -> None:
    incoming: dict[int, int] = defaultdict(int)
    for edge in edges:
        incoming[edge.target] += edge.multiplicity
    assert incoming[2] == factors[2] + 1
    assert all(incoming[p] == exponent for p, exponent in factors.items() if p != 2)

    # Receiver-local weights include exponent, residue and logarithmic size.
    weights = {
        p: Fraction((p % 8) * 11 + factors[p] * 17 + int(log2(p)) * 23, 7)
        for p in factors
    }
    lhs = sum(Fraction(edge.multiplicity) * weights[edge.target] for edge in edges)
    rhs = sum(Fraction(exponent) * weights[p] for p, exponent in factors.items())
    assert lhs - rhs == weights[2]
    print(f"  weighted conservation defect = w(2) = {weights[2]}")


def cycle_certificate(cycle: tuple[int, ...], factors: dict[int, int], edges: list[Edge]) -> str:
    """Display every requested local feature on the edges of an obstruction."""
    by_pair = {(edge.source, edge.target): edge for edge in edges}
    terms = []
    for index, source in enumerate(cycle):
        target = cycle[(index + 1) % len(cycle)]
        edge = by_pair[source, target]
        exponent = factors[source]
        dyadic_cost = upn.factorization(source**exponent + 1).get(2, 0)
        local_type = "R" if exponent > 1 else "S"
        terms.append(
            f"{source}^{exponent}->{target}"
            f"[type={local_type},v2={dyadic_cost},m={edge.multiplicity},"
            f"bits={source.bit_length()},r8={source % 8}]"
        )
    return " ; ".join(terms)


def main() -> None:
    print("EXPERIMENT 03: local-potential and conservation-law search")
    for number in upn.KNOWN_UPNS:
        factors, edges = graph(number)
        vertices = sorted(factors)
        assert upn.is_unitary_perfect(number)
        conservation_audit(number, factors, edges)
        cycles = odd_cycles(vertices, edges, low_only=False)
        low_cycles = odd_cycles(vertices, edges, low_only=True)
        margin = maximum_margin(vertices, edges, low_only=False)
        low_margin = maximum_margin(vertices, edges, low_only=True)
        print(
            f"N={number} vertices={len(vertices)} edges={len(edges)} "
            f"margin={margin:.12g} low_margin={low_margin:.12g}"
        )
        print(f"  odd cycles={cycles or 'none'}")
        print(f"  low-multiplicity odd cycles={low_cycles or 'none'}")
        for cycle in cycles:
            print(f"  cycle certificate: {cycle_certificate(cycle, factors, edges)}")

    print("synthetic one-repeated-source cycles")
    for length in (2, 3, 4, 5, 8, 13, 21, 34):
        recharge = recharge_for_cycle(length)
        assert abs(recharge - length) < 1e-8
        print(f"  length={length:2d} minimum repeated recharge={recharge:.12g}")


if __name__ == "__main__":
    main()
