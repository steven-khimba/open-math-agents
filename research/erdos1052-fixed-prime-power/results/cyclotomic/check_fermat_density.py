#!/usr/bin/env python3
"""Verify exact weighted-word bounds for three Fermat descendants."""

from itertools import product
from math import lcm


def order_of_two(p):
    a = 2 % p
    order = 1
    while a != 1:
        a = 2 * a % p
        order += 1
    return order


def predecessor_graph(moduli):
    allowed = tuple(
        range(1, 4) if p == 5 else range(1, p - 1) for p in moduli
    )
    states = tuple(product(*allowed))
    indices = {state: i for i, state in enumerate(states)}
    period = lcm(2, *(order_of_two(p) for p in moduli))

    # Sum (4/5)**g over positive gaps in each odd class modulo period.
    denominator = 5**period - 4**period
    transitions = [
        (tuple(pow(2, -g, p) for p in moduli), 4**g * 5**(period - g))
        for g in range(1, period, 2)
    ]
    rows = []
    for state in states:
        row = {}
        for inverses, weight in transitions:
            predecessor = tuple(
                (r + 1) * inv % p
                for r, inv, p in zip(state, inverses, moduli)
            )
            column = indices.get(predecessor)
            if column is not None:
                row[column] = row.get(column, 0) + weight
        rows.append(tuple(row.items()))
    return rows, denominator


def certificate(moduli):
    rows, denominator = predecessor_graph(moduli)
    weights = [1] * len(rows)
    for iteration in range(1, 500):
        dots = [sum(a * weights[j] for j, a in row) for row in rows]
        if all(dot <= denominator * (v - 1) for dot, v in zip(dots, weights)):
            return len(rows), sum(weights), max(weights), iteration
        weights = [
            1 + (dot + denominator - 1) // denominator for dot in dots
        ]
    raise AssertionError(f"No finite weight certificate obtained for {moduli}")


if __name__ == "__main__":
    for moduli in ((5, 7, 13, 17), (5, 7, 11, 13)):
        states, total, maximum, iterations = certificate(moduli)
        print(
            f"moduli={moduli} states={states} weight_sum={total} "
            f"max_weight={maximum} iterations={iterations}"
        )
