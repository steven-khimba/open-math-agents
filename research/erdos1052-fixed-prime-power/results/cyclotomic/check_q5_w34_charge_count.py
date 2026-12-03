"""Verify that q=5, w=34 needs at least eight charged core vertices."""

from fractions import Fraction
from functools import cache
from math import floor, prod
from pathlib import Path

from check_q5_s2_core_terminal_roots import verify_forbidden
from check_q5_s2_exact_core import could_be_prime
from check_q5_s2_extra_core_orders import verify_new_orders
from check_q5_w34_core_packing import (
    BITS, FORCED_BINARY, LARGE, SCALE, SMALL, SPAN, W, ceil, eligible_subtrees,
    ordinary_children, pack, projected_groups, tail_bounds,
)


EXPONENT = 556
FIRST_CHARGED = 2*5**25-1
OUTER = 2**26


@cache
def new_leaf_cap(cutoff):
    span = cutoff.bit_length() | 1
    while 2**span-1 <= cutoff:
        span += 2
    cap = Fraction(1, 5**24)
    for _ in range(10):
        leaf = 2**span-1
        if could_be_prime(leaf):
            cap += Fraction(2, leaf-1)
        span += 2
    return cap + Fraction(8, 3*(2**span-2))


@cache
def path_cap(root, cutoff):
    multiplier = (cutoff+1)//root + 1
    multiplier += (2-multiplier)%6
    for _ in range(32):
        label = multiplier*root-1
        if (label >= FIRST_CHARGED or multiplier % 5) and could_be_prime(label):
            break
        multiplier += 6
    return Fraction(2, multiplier*root-2)


def continuation(frontier, span, paid):
    remaining = Fraction(2**(span+1)*313*prod(frontier)*5**EXPONENT,
                         5**paid*(5**EXPONENT+1))
    neutral_span = span - 4 - paid%2
    nodes = unresolved = 0

    def descend(last, target, spare, roots):
        nonlocal nodes, unresolved
        nodes += 1
        if target <= 1:
            return
        lower = max(last, floor(1/(target-1)))
        residual = 1 - 1/target
        charged = Fraction(4, FIRST_CHARGED)
        if residual > Fraction(spare, lower+1)+charged:
            return
        if residual > new_leaf_cap(lower)+sum(path_cap(p, lower) for p in roots):
            return
        beyond = max(lower, OUTER)
        outside = min(Fraction(spare, beyond+1)+charged,
                      new_leaf_cap(beyond)+sum(path_cap(p, beyond) for p in roots))
        if residual <= outside:
            unresolved += 1
        if lower >= OUTER or not spare:
            return
        subsets = [(1, ())]
        for p in roots:
            subsets.extend((p*a, (*children, p)) for a, children in tuple(subsets) if 2*p*a-1 <= OUTER)
        for multiplier, children in subsets:
            shift = max(1, ((lower+1)//multiplier).bit_length()) | 1
            while shift <= spare and (multiplier << shift)-1 <= OUTER:
                label = (multiplier << shift)-1
                if could_be_prime(label):
                    next_roots = tuple(p for p in roots if p not in children) + (label,)
                    descend(label, target*Fraction(label, label+1), spare-shift, next_roots)
                shift += 2

    if neutral_span >= 0:
        descend(LARGE, remaining, neutral_span, frontier)
    return nodes, unresolved


def main():
    bad = verify_forbidden() | verify_new_orders()
    assert [m for m in range(3, 191, 2) if all(m % r for r in bad)] == [139]
    roots, leaves = eligible_subtrees(5, LARGE)
    mandatory = sum(1 << leaves.index(p) for p in FORCED_BINARY[W])
    bits = {p: 1 << index for index, p in enumerate(roots)}
    closures = {}
    for label, bit in bits.items():
        closures[label] = bit | sum(closures[child] for child in ordinary_children(label))
    (fresh, _), paths = tail_bounds(BITS, BITS+2, True)

    def refined_tail(frontier):
        return ceil((fresh+paths(frontier))*SCALE)

    def collect(seen, frontier):
        cut = tuple(p for p, bit in bits.items() if frontier & bit)
        labels = tuple(p for p, bit in bits.items() if seen & bit)
        cases.append((cut, labels))

    cases = []
    projections = projected_groups(Path(__file__).with_name('q5-projected-core-cuts.out'), W, SMALL)
    for required, current in projections:
        assert required == (313,)
        assert not pack(roots, mandatory, bits, closures, refined_tail, required, current, 2)[2]
        pack(roots, mandatory, bits, closures, refined_tail, required, current, 3, collect)
    assert len(cases) == len(set(cases)) == 11
    total = 0
    for frontier, labels in cases:
        assert 79 in labels and 199 in labels and sum((p+1) % 5 == 0 for p in labels) == 3
        assert closures[313] | sum(closures[p] for p in frontier) == sum(bits[p] for p in labels)
        assert sum(roots[p][1] for p in (313, *frontier)) <= 11
        span = SPAN - sum(roots[p][2] for p in (313, *frontier))
        paid = W + sum(roots[p][1] for p in (313, *frontier))
        nodes, unresolved = continuation(frontier, span, paid)
        print(frontier, nodes, 'states, unresolved', unresolved)
        assert not unresolved
        total += nodes
    assert total == 24
    print('Excluded eleven cuts with three low charged labels and seven charged labels in all.')


if __name__ == '__main__':
    main()
