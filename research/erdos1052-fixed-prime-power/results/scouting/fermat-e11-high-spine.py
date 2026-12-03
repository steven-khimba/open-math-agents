#!/usr/bin/env python3
"""Replay the bounded side-product cut for the charged 3^11 Fermat root."""

from array import array
from bisect import bisect_right
from itertools import combinations
from math import isqrt, prod

BOUND = 10_000_000
CORE = {7, 17, 67, 83, 331, 661}
CAP = 7


def least_factors(limit):
    factors = array("I", range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if factors[p] == p:
            for n in range(p * p, limit + 1, p):
                if factors[n] == n:
                    factors[n] = p
    return factors

def closures(bound=BOUND):
    factors = least_factors(bound + 1)
    viable = {}
    for p in range(5, bound + 1, 2):
        if factors[p] != p or p in CORE:
            continue
        n = p + 1
        charge = 0
        members = {p}
        while n % 2 == 0:
            n //= 2
        while n % 3 == 0:
            n //= 3
            charge += 1
        while n > 1:
            child = factors[n]
            n //= child
            if child not in viable:
                break
            child_members, child_charge = viable[child]
            if members & child_members:
                break
            members.update(child_members)
            charge += child_charge
            if charge > CAP:
                break
        else:
            viable[p] = (frozenset(members), charge)
    return viable

def side_sets(viable, bound=BOUND):
    good = [p for p in viable if p % 3 == 1]
    result = {}

    def visit(first, product, roots, members, charge):
        result[product] = roots
        for i in range(first, bisect_right(good, bound // product)):
            p = good[i]
            child_members, child_charge = viable[p]
            if charge + child_charge <= CAP and not members & child_members:
                visit(
                    i + 1,
                    product * p,
                    roots + (p,),
                    members | child_members,
                    charge + child_charge,
                )

    visit(0, 1, (), frozenset(), 0)
    return result


def analyze(sides):
    reach = {}
    cycles = []
    max_bits = 0
    max_record = None
    max_reach = 0
    for d, primes in sorted(sides.items()):
        entries = {1: 0}
        for size in range(len(primes)):
            for ps in combinations(primes, size):
                for n, bits in reach[prod(ps)].items():
                    entries[n] = max(entries.get(n, 0), bits)
        next_n = {}
        m = 3 * d
        for n, bits in entries.items():
            seen = set()
            origin = n
            while n not in seen:
                seen.add(n)
                total = n + m
                k = (total & -total).bit_length() - 1
                if bits + k > max_bits:
                    max_bits = bits + k
                    max_record = (d, origin, n, bits, k)
                if k % 2 == 0:
                    break
                bits += k
                n = total >> k
                next_n[n] = max(next_n.get(n, 0), bits)
            else:
                cycles.append((d, origin, n, len(seen)))
        reach[d] = next_n
        max_reach = max(max_reach, len(next_n))
    return max_bits, max_record, max_reach, cycles


if __name__ == "__main__":
    viable = closures()
    sides = side_sets(viable)
    assert (len(viable), len(sides)) == (54892, 36797)
    assert analyze(sides) == (75, (2662249, 38461, 4026293, 71, 4), 916, [])
    print("All 36,797 side products checked; no all-odd cycle; 75 bits suffice.")
