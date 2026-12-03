"""Verify mandatory binary leaf labels in selected high-height q=5 lanes."""

from fractions import Fraction
import sys

from check_q5_frontier_paths import eligible_subtrees, possible_cut, tail_bounds, terminal_sets


MANDATORY = {
    21: (7, 127, 199, 499),
    33: (19, 31),
    34: (7, 19, 31, 499),
    39: (19, 499),
    40: (7, 19),
    42: (31, 127, 199, 499, 1249),
    46: (7, 31, 499),
}


if __name__ == '__main__':
    bits, outer_bits = 14, 20
    roots, leaves = eligible_subtrees(5, 1 << bits)
    bounds, compatible = tail_bounds(bits, outer_bits, True)
    terminals = terminal_sets(bits)
    binary_error = 1 + Fraction(1, 32768)
    for w in map(int, sys.argv[1:] or MANDATORY):
        for prime in MANDATORY[w]:
            nodes = 0
            for configuration in terminals:
                survives, visits = possible_cut(
                    w, 2, roots, leaves, bits, binary_error, bounds, configuration, compatible, (prime,),
                )
                assert not survives
                nodes += visits
            print('w', w, 'requires binary leaf', prime, 'nodes', nodes)
