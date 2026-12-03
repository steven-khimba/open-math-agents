"""Bound the next ordinary leaf from a certified retained prefix gap."""

import argparse
from fractions import Fraction

from check_e11_fork_threshold import additional_reciprocal_mass, allowed_label, neutral_starts


def charge(label):
    shift = label + 1
    spent = 0
    while shift % 3 == 0:
        shift //= 3
        spent += 1
    return spent


def next_leaf_menu(prefix, bits):
    free = 5 - sum(map(charge, prefix))
    assert free >= 0 and 1 <= bits < 95
    minimum_loss = Fraction(1, 2**bits) - Fraction(1, 2**95)
    last = prefix[-1]
    bound = 1 << last.bit_length()
    while 4 * Fraction(bound, bound-1) * additional_reciprocal_mass(bound, free) >= minimum_loss:
        bound *= 2
    candidates = [(p, 0) for p in neutral_starts(last) if p <= bound]
    for spent in range(1, free+1):
        shift = 2 * 3**spent
        while shift-1 <= bound:
            p = shift-1
            if p > last and allowed_label(p):
                candidates.append((p, spent))
            shift *= 2
    if bound > 2**120:
        raise ValueError('Neutral enumeration above the screening threshold requires more exponents')
    return bound, sorted(candidates)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bits', type=int)
    parser.add_argument('prefix', type=int, nargs='+')
    args = parser.parse_args()
    bound, candidates = next_leaf_menu(args.prefix, args.bits)
    print(f'cutoff={bound} bits={bound.bit_length()-1} labels={len(candidates)}')
    for p, spent in candidates:
        print(p, spent)
