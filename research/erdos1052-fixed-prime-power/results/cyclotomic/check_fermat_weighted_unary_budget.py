#!/usr/bin/env python3
"""Compute exact lower bounds on unary cost before the terminal unit run."""

from heapq import heapify, heappop, heappush
from math import gcd, lcm

from check_fermat_small_gap_leaf_classes import GAP_FIVE_SCREENS, residue_graph


PERIOD = 13860
CAP = 64


def class_costs(primes, unit_cost):
    modulus, orders, admissible, terminal = residue_graph(primes)
    period = lcm(4, *orders)
    reverse_edges = [
        (pow(2, -gap, modulus), gap + unit_cost - 1)
        for gap in range(1, period, 4)
        if gap + unit_cost - 1 <= CAP
    ]
    costs = {state: 0 for state in terminal}
    pending = [(0, state) for state in terminal]
    heapify(pending)
    while pending:
        cost, state = heappop(pending)
        if costs[state] != cost:
            continue
        for inverse, edge_cost in reverse_edges:
            new_cost = cost + edge_cost
            if new_cost > CAP:
                continue
            predecessor = (state + 1) * inverse % modulus
            if admissible[predecessor] and new_cost < costs.get(predecessor, CAP + 1):
                costs[predecessor] = new_cost
                heappush(pending, (new_cost, predecessor))
    return period, {
        k: costs.get((pow(2, k, modulus) - 1) % modulus, CAP + 1)
        for k in range(1, period, 4)
        if gcd(k, period) == 1
    }


def combined_costs(unit_cost):
    combined = {k: 0 for k in range(1, PERIOD, 4) if gcd(k, PERIOD) == 1}
    assert len(combined) == 1440
    for primes in GAP_FIVE_SCREENS:
        period, costs = class_costs(primes, unit_cost)
        assert PERIOD % period == 0
        for k, cost in combined.items():
            combined[k] = max(cost, costs[k % period])
    return list(combined.values())


def main():
    span = combined_costs(1)
    excess = combined_costs(0)
    assert sum(span) == 59928 and max(span) == 60
    assert sum(cost <= 21 for cost in span) == 6
    assert sum(cost <= 34 for cost in span) == 107
    assert sum(excess) == 42396 and max(excess) == 48
    print('span', sum(span), max(span), sum(cost <= 21 for cost in span),
          sum(cost <= 34 for cost in span))
    print('nonunit excess', sum(excess), max(excess))


if __name__ == '__main__':
    main()
