#!/usr/bin/env python3
"""Exhaust binary prefixes for a charged Fermat root and two pure children."""

import argparse
from functools import lru_cache


ALLOWED = {5: (1, 2, 3), 7: (1, 2, 3, 4, 5)}
MODULI = tuple(ALLOWED)
INITIAL = tuple(sum(1 << r for r in ALLOWED[p]) for p in MODULI)


@lru_cache(maxsize=None)
def predecessor_mask(mask, gap, p):
    """Possible predecessor residues after dividing a pure shift by 2**gap."""
    result = 0
    inverse = pow(2, -gap, p)
    for residue in ALLOWED[p]:
        if mask & (1 << residue):
            predecessor = (residue + 1) * inverse % p
            if predecessor in ALLOWED[p]:
                result |= 1 << predecessor
    return result


def advance(masks, bit, gap):
    if not bit:
        return masks
    return tuple(
        predecessor_mask(mask, gap, p) for mask, p in zip(masks, MODULI)
    )


def replay(multiplier, precision):
    # x, y are the signed binary residues of the two high children.
    # Their last 1 positions and their possible mod-5, mod-7 residues
    # record the most recent high predecessors already read.
    states = [(1, 1, 0, 0, INITIAL, INITIAL)]
    peak = 1
    for position in range(1, precision):
        next_states = []
        for x, y, last_x, last_y, residues_x, residues_y in states:
            assert (1 - multiplier * x * y) % (1 << position) == 0
            carry = ((1 - multiplier * x * y) >> position) & 1
            gap_x = position - last_x
            gap_y = position - last_y
            for bit_x in (0, 1):
                bit_y = carry ^ bit_x
                if bit_x and gap_x % 2 == 0:
                    continue
                if bit_y and gap_y % 2 == 0:
                    continue
                next_x = advance(residues_x, bit_x, gap_x)
                next_y = advance(residues_y, bit_y, gap_y)
                if not all(next_x) or not all(next_y):
                    continue
                next_states.append((
                    x + (bit_x << position),
                    y + (bit_y << position),
                    position if bit_x else last_x,
                    position if bit_y else last_y,
                    next_x,
                    next_y,
                ))
        states = next_states
        peak = max(peak, len(states))
        if not states:
            return position + 1, 0, peak
    return precision, len(states), peak


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, default=1, help="ordinary side product")
    parser.add_argument("--bits", type=int, default=50, help="maximum precision")
    args = parser.parse_args()
    if args.side < 1 or args.side % 2 == 0 or args.side % 3 == 0:
        parser.error("--side must be positive and coprime to 6")
    if args.bits < 2:
        parser.error("--bits must be at least 2")
    expected = (
        (22, 0, 8), (44, 0, 24), (43, 0, 12), (23, 0, 10),
        (30, 0, 10), (24, 0, 13), (23, 0, 6), (19, 0, 10),
        (46, 0, 18), (38, 0, 20), (15, 0, 4), (15, 0, 6),
        (47, 0, 12), (34, 0, 8),
    )
    for charge, expected_result in enumerate(expected, start=1):
        result = replay(3**charge * args.side, args.bits)
        if args.side == 1 and args.bits >= 47:
            assert result == expected_result
        bits, survivors, peak = result
        print(f"charge={charge} side={args.side} bits={bits} survivors={survivors} peak={peak}")
