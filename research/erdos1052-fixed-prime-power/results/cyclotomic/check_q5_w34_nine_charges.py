"""Verify that q=5, w=34 needs at least nine charged core vertices."""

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


MIN_EXPONENT = 556
SMALL_CHARGE = 13


@cache
def leaf_cap(cutoff, small, minimum_charge):
    span = cutoff.bit_length() | 1
    while 2**span-1 <= cutoff:
        span += 2
    cap = Fraction(1, 5**(minimum_charge-1))
    if small:
        cap += Fraction(2, cutoff)
    for _ in range(10):
        label = 2**span-1
        if could_be_prime(label):
            cap += Fraction(2, label-1)
        span += 2
    return cap + Fraction(8, 3*(2**span-2))


@cache
def path_cap(root, cutoff, small, first_charged):
    multiplier = (cutoff+1)//root + 1
    multiplier += (2-multiplier)%6
    for _ in range(32):
        label = multiplier*root-1
        if (small or label >= first_charged or multiplier % 5) and could_be_prime(label):
            break
        multiplier += 6
    return Fraction(2, multiplier*root-2)


def continuation(frontier, span, paid, low_charged, exponent=None):
    upper = Fraction(2**(span+1)*313*prod(frontier), 5**paid)
    correction = Fraction(5**(exponent or MIN_EXPONENT), 5**(exponent or MIN_EXPONENT)+1)
    lower = upper*correction
    if exponent is not None:
        upper = lower
    nodes = unresolved = 0

    def descend(last, low, high, span, paid, remaining, optional, roots):
        nonlocal nodes, unresolved
        nodes += 1
        if high <= 1:
            return
        cutoff = max(last, floor(1/(high-1)))
        residual = 1 - 1/low
        neutral = span - remaining - paid%2
        if neutral < 0:
            return
        if low_charged == 4:
            minimum = 17
            outer = 2**32
        elif optional:
            minimum = SMALL_CHARGE
            outer = 2*5**minimum-2
        else:
            factor = 2**(remaining-1)
            minimum = max(SMALL_CHARGE, ceil(Fraction(MIN_EXPONENT, factor))-paid)
            outer = min(2**36, 2*5**minimum-2)
        first = 2*5**minimum-1

        def cap(limit):
            small = optional and limit < outer
            charged = Fraction(remaining-small, max(first, limit+1)) + Fraction(small, limit+1)
            count_bound = Fraction(neutral, limit+1) + charged
            path_bound = leaf_cap(limit, small, minimum) + sum(path_cap(p, limit, small, first) for p in roots)
            return min(count_bound, path_bound)

        if residual > cap(cutoff):
            return
        if residual <= cap(max(cutoff, outer)):
            unresolved += 1
        if cutoff >= outer:
            return
        subsets = [(1, ())]
        for p in roots:
            subsets.extend((p*a, (*children, p)) for a, children in tuple(subsets) if 2*p*a-1 <= outer)
        for product, children in subsets:
            for charge in range(SMALL_CHARGE if optional else 1):
                available = neutral if not charge else span-(remaining-1)-(paid+charge)%2
                odd = product*5**charge
                shift = max(1, ((cutoff+1)//odd).bit_length())
                shift += (1-charge-shift)%2
                while shift <= available and (odd << shift)-1 <= outer:
                    label = (odd << shift)-1
                    if could_be_prime(label):
                        ratio = Fraction(label, label+1)
                        new_roots = tuple(p for p in roots if p not in children) + (label,)
                        descend(label, low*ratio, high*ratio, span-shift, paid+charge,
                                remaining-bool(charge), optional and not charge, new_roots)
                    shift += 2

    descend(LARGE, lower, upper, span, paid, 8-low_charged, low_charged == 3, frontier)
    return nodes, unresolved


def main():
    bad = verify_forbidden() | verify_new_orders()
    exponents = [4*m for m in range(3, 213, 2) if all(m % r for r in bad)]
    assert exponents == [556, 764, 796]
    roots, leaves = eligible_subtrees(5, LARGE)
    forbidden = sum(1 << leaves.index(p) for p in FORCED_BINARY[W])
    bits = {p: 1 << index for index, p in enumerate(roots)}
    closures = {}
    for label, bit in bits.items():
        closures[label] = bit | sum(closures[child] for child in ordinary_children(label))
    (fresh, _), paths = tail_bounds(BITS, BITS+2, True)

    def refined_tail(frontier):
        return ceil((fresh+paths(frontier))*SCALE)

    cases = {3: set(), 4: set()}

    def collect(seen, frontier):
        cut = tuple(p for p, bit in bits.items() if frontier & bit)
        labels = tuple(p for p, bit in bits.items() if seen & bit)
        assert 79 in labels and 199 in labels and max(labels) <= LARGE
        charged = sum((p+1) % 5 == 0 for p in labels)
        assert sum(closures[p] for p in (313, *cut)) == seen
        cases[charged].add(cut)

    projections = projected_groups(Path(__file__).with_name('q5-projected-core-cuts.out'), W, SMALL)
    for required, current in projections:
        assert required == (313,)
        pack(roots, forbidden, bits, closures, refined_tail, required, current, 4, collect)
    assert [len(cases[k]) for k in (3, 4)] == [11, 306]
    for low_charged in (3, 4):
        for exponent in ([None] if low_charged == 3 else exponents):
            total_nodes = 0
            for frontier in sorted(cases[low_charged]):
                span = SPAN - sum(roots[p][2] for p in (313, *frontier))
                paid = W + sum(roots[p][1] for p in (313, *frontier))
                assert paid <= 37+8*(low_charged-2)
                nodes, unresolved = continuation(frontier, span, paid, low_charged, exponent)
                assert not unresolved
                total_nodes += nodes
            print(low_charged, 'low charged roots;', len(cases[low_charged]), 'cuts;',
                  'exact exponent', exponent, ';', total_nodes, 'states; no continuation')


if __name__ == '__main__':
    main()
