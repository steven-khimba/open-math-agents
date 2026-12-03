"""Exact joint cut replay for the odd-valuation 257 binary seed branch."""

from array import array
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import chain
from math import isqrt
from typing import NamedTuple

from check_isolated_three_charge_cap import primes_through


Q = 257
BINARY_ERROR = 1 + Fraction(1, 2**104)
CORE_ERROR = 1 + Fraction(1, Q**1024)


class Subtree(NamedTuple):
    label: int
    leaves: int
    charge: int
    span: int
    contains_five: bool
    gain: Fraction


def eligible_subtrees(cutoff):
    least = array('I', range(cutoff + 2))
    for divisor in range(2, isqrt(cutoff + 1) + 1):
        if least[divisor] != divisor:
            continue
        for multiple in range(divisor * divisor, cutoff + 2, divisor):
            if least[multiple] == multiple:
                least[multiple] = divisor

    roots = {}
    leaves = []
    for p in chain((3, 5), range(7, cutoff + 1, 6)):
        if p == Q or least[p] != p:
            continue
        shift = p + 1
        span = (shift & -shift).bit_length() - 1
        shift >>= span
        charge = 0
        while shift % Q == 0:
            shift //= Q
            charge += 1
        leaf_mask = 0
        contains_five = p == 5
        while shift > 1:
            child = least[shift]
            shift //= child
            tree = roots.get(child)
            if tree is None or tree.leaves & leaf_mask:
                break
            leaf_mask |= tree.leaves
            charge += tree.charge
            span += tree.span
            contains_five |= tree.contains_five
        else:
            if not leaf_mask:
                leaf_mask = 1 << len(leaves)
                leaves.append(p)
            gain = Fraction((1 << span) * Q**charge, p)
            roots[p] = Subtree(p, leaf_mask, charge, span, contains_five, gain)
    assert leaves[0] == 3
    return tuple(roots.values()), leaves


@cache
def omitted_leaf_tail(bits, sharp, q=Q):
    cutoff = 1 << bits
    sieve = primes_through(5000) if sharp else ()

    def could_be_prime(label):
        return all(label % divisor or label == divisor for divisor in sieve)

    exponent = (bits + 1) | 1
    tail = Fraction(0)
    for _ in range(10 if sharp else 0):
        if could_be_prime(2**exponent - 1):
            tail += Fraction(2, 2**exponent - 2)
        exponent += 2
    tail += Fraction(8, 3 * (2**exponent - 2))

    power = q
    while 2 * power < (cutoff << 20):
        shift = 2 * power
        while shift <= cutoff + 1 or shift % 3 != 2:
            shift *= 2
        for _ in range(10 if sharp else 0):
            if could_be_prime(shift - 1):
                tail += Fraction(2, shift - 2)
            shift *= 4
        tail += Fraction(8, 3 * (shift - 2))
        power *= q
    return tail + Fraction(8 * q, 3 * (2 * power - 2) * (q - 1))


def possible_cut(u, bits, roots, leaves, sharp=False):
    power = Q**u
    core_span = power.bit_length() - 1
    binary_ceiling = Fraction(power, 1 << core_span)
    core_ceiling = 2 / binary_ceiling
    if binary_ceiling >= Fraction(8, 5):
        binary_owns_five = True
    elif core_ceiling >= Fraction(8, 5):
        binary_owns_five = False
    else:
        return False, 0

    cutoff = 1 << bits
    leaf_tail = omitted_leaf_tail(bits, sharp)
    coarse_factor = 1 - leaf_tail - Fraction(2 * len(leaves), cutoff)
    lower_binary = binary_ceiling * coarse_factor / BINARY_ERROR
    lower_core = core_ceiling * coarse_factor / CORE_ERROR
    options = defaultdict(list)
    marked = []
    for root in roots:
        if root.leaves & 1:
            if root.contains_five:
                marked.append(root)
            continue
        bits_left = root.leaves
        while bits_left:
            leaf = bits_left & -bits_left
            options[leaf].append(root)
            bits_left ^= leaf
    for trees in options.values():
        trees.sort(key=lambda tree: tree.gain, reverse=True)

    @cache
    def largest(mask, budget, binary):
        if not mask:
            return Fraction(1)
        leaf = mask & -mask
        best = largest(mask ^ leaf, budget, binary)
        for tree in options[leaf]:
            cost = tree.charge if binary else tree.span
            if tree.leaves & mask == tree.leaves and cost <= budget:
                best = max(best, tree.gain * largest(mask ^ tree.leaves, budget - cost, binary))
        return best

    @cache
    def terminal_tail(p):
        if not sharp:
            return Fraction(0)
        multiplier = (cutoff + 1) // p + 1
        residue = 4 if p == 5 else 2
        multiplier += (residue - multiplier) % 6
        return Fraction(2, multiplier * p - 2)

    nodes = 0

    def visit(mask, charge, span, gain_b, gain_c, paths_b, paths_c):
        nonlocal nodes
        nodes += 1
        if gain_b > binary_ceiling or gain_c > core_ceiling:
            return False
        if sharp:
            if (gain_b * BINARY_ERROR >= binary_ceiling * (1 - leaf_tail - paths_b)
                    and gain_c * CORE_ERROR >= core_ceiling * (1 - leaf_tail - paths_c)):
                return True
        elif gain_b >= lower_binary and gain_c >= lower_core:
            return True
        if not mask or gain_b * largest(mask, charge, True) < lower_binary:
            return False
        if gain_c * largest(mask, span, False) < lower_core:
            return False
        leaf = mask & -mask
        for tree in options[leaf]:
            if tree.leaves & mask != tree.leaves:
                continue
            others = mask ^ tree.leaves
            path = terminal_tail(tree.label)
            if tree.charge <= charge and visit(
                others, charge - tree.charge, span, gain_b * tree.gain, gain_c, paths_b + path, paths_c,
            ):
                return True
            if tree.span <= span and visit(
                others, charge, span - tree.span, gain_b, gain_c * tree.gain, paths_b, paths_c + path,
            ):
                return True
        return visit(mask ^ leaf, charge, span, gain_b, gain_c, paths_b, paths_c)

    full_mask = (1 << len(leaves)) - 1
    no_tail = Fraction(0)
    for tree in marked:
        mask = full_mask ^ tree.leaves
        tail = terminal_tail(tree.label)
        if binary_owns_five:
            if tree.charge < u and visit(mask, u - 1 - tree.charge, core_span, tree.gain, 1, tail, no_tail):
                return True, nodes
        elif tree.span <= core_span and visit(mask, u - 1, core_span - tree.span, 1, tree.gain, no_tail, tail):
            return True, nodes
    return False, nodes


if __name__ == '__main__':
    roots, leaves = eligible_subtrees(1 << 18)
    assert (len(roots), len(leaves)) == (329, 8)
    residual = []
    nodes = 0
    for u in range(1, 181):
        survives, visits = possible_cut(u, 18, roots, leaves)
        nodes += visits
        if survives:
            residual.append(u)
    assert residual == [44], residual
    print('Cutoff 2^18:', nodes, 'nodes; sole relaxed lane', residual, flush=True)
    roots, leaves = eligible_subtrees(1 << 20)
    assert (len(roots), len(leaves)) == (573, 11)
    survives, visits = possible_cut(44, 20, roots, leaves, sharp=True)
    assert not survives
    print('Cutoff 2^20:', visits, 'nodes; u=44 excluded')
    print('All 180 odd-valuation effective charge lanes excluded.')
