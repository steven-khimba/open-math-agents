"""Use eligible suppliers beyond the small joint cutoff to bound path tails."""

from ast import literal_eval
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from pathlib import Path

from check_q5_two_packet_cut import BINARY_ERROR, Q, eligible_subtrees, omitted_leaf_tail, possible_cut


SCALE = 2**48


def rounded(numerator, denominator):
    return (SCALE * numerator + denominator - 1) // denominator


def ordinary_children(label):
    shift = label + 1
    shift //= shift & -shift
    while shift % Q == 0:
        shift //= Q
    divisor = 7
    while divisor * divisor <= shift:
        if shift % divisor == 0:
            yield divisor
            shift //= divisor
        divisor += 6
    if shift > 1:
        yield shift


def tail_bounds(bits, outer_bits, compatible=False):
    small, outer = 1 << bits, 1 << outer_bits
    roots, leaves = eligible_subtrees(Q, outer)

    def beyond_outer(p):
        multiplier = (outer + 1) // p + 1
        multiplier += (2 - multiplier) % 6
        return rounded(2, multiplier * p - 2)

    best_parent = {}
    omitted_leaves = {leaf for leaf in leaves if leaf > small}
    omitted_leaf_sum = 0
    low_labels = [p for p in roots if p <= small]
    low_bits = {p: 1 << index for index, p in enumerate(low_labels)}
    projected = dict(low_bits)
    if compatible:
        for label in roots:
            if label > small:
                # The children have disjoint ordinary support.
                projected[label] = sum(projected[child] for child in ordinary_children(label))
    parent_options = defaultdict(dict)
    for label in reversed(roots):
        if label <= small:
            break
        path = rounded(1, label) + max(best_parent.get(label, 0), beyond_outer(label))
        if label in omitted_leaves:
            omitted_leaf_sum += path
        for child in ordinary_children(label):
            best_parent[child] = max(best_parent.get(child, 0), path)
            if compatible and child <= small:
                mask = projected[label]
                options = parent_options[child]
                options[mask] = max(options.get(mask, 0), path)

    terminal_tails = {
        p: Fraction(max(best_parent.get(p, 0), beyond_outer(p)), SCALE)
        for p in low_labels
    }
    unseen_leaves = omitted_leaf_tail(outer_bits, True, Q)
    leaf_tail = unseen_leaves + Fraction(omitted_leaf_sum, SCALE)
    leaf_tail = Fraction(rounded(leaf_tail.numerator, leaf_tail.denominator), SCALE)
    if not compatible:
        return (leaf_tail, terminal_tails), None

    base = [beyond_outer(p) for p in low_labels]
    menus = [
        sorted(parent_options[p].items(), key=lambda entry: entry[1], reverse=True)
        for p in low_labels
    ]

    @lru_cache(maxsize=131072)
    def compatible_tails(mask):
        bound = 0
        unseen = mask
        while unseen:
            one = unseen & -unseen
            index = one.bit_length() - 1
            cap = base[index]
            for needed, path in menus[index]:
                if path <= cap:
                    break
                if needed & mask == needed:
                    cap = path
                    break
            bound += cap
            unseen ^= one
        return Fraction(bound, SCALE)

    return (leaf_tail, terminal_tails), compatible_tails


def previous_charges():
    rows = Path(__file__).with_name('q5-two-packet-cut.out').read_text().splitlines()
    row = next(line for line in rows if line.startswith('core height 2 ') and 'nodes; remaining [' in line)
    charges = literal_eval(row[row.index('['):])
    assert len(charges) == 48 and 95 in charges
    return sorted(set(charges) - {95})


def terminal_sets(bits):
    rows = Path(__file__).with_name('q5-s2-core-terminal-roots.out').read_text().splitlines()
    labels = [
        int(row.split()[0]) for row in rows
        if ' odd order ' in row and int(row.split()[0]) <= 1 << 15
    ]
    assert labels == [313, 11113, 12073, 21193, 30937]
    optional = [label for label in labels[1:] if label <= 1 << bits]
    return [(313, *subset) for size in range(len(optional) + 1) for subset in combinations(optional, size)]


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('bits', type=int, nargs='?', default=14)
    parser.add_argument('outer_bits', type=int, nargs='?', default=20)
    parser.add_argument('--core-terminals', action='store_true')
    parser.add_argument('--compatible', action='store_true')
    parser.add_argument('--charges', type=int, nargs='+')
    args = parser.parse_args()
    bits, outer_bits = args.bits, args.outer_bits
    assert 14 <= bits < outer_bits
    assert not args.core_terminals or bits <= 15
    roots, leaves = eligible_subtrees(Q, 1 << bits)
    bounds, compatible_tails = tail_bounds(bits, outer_bits, args.compatible)
    binary_error = 1 + Fraction(1, 32768)
    assert BINARY_ERROR < binary_error
    print(f'frontier 2^{bits}; path refinement through 2^{outer_bits}; omitted-leaf sum bound', bounds[0], flush=True)
    configurations = terminal_sets(bits) if args.core_terminals else [None]
    if args.core_terminals:
        print('Allowed core terminal sets:', configurations, flush=True)
    excluded = []
    charges = previous_charges()
    if args.charges:
        assert set(args.charges) <= set(charges)
        charges = sorted(set(args.charges))
    for w in charges:
        nodes = 0
        for terminals in configurations:
            survives, visits = possible_cut(
                w, 2, roots, leaves, bits, binary_error, bounds, terminals, compatible_tails,
            )
            nodes += visits
            if survives:
                break
        if not survives:
            excluded.append(w)
        print(w, survives, nodes, flush=True)
    print('Excluded', excluded, 'from', len(charges), 'charges.')
