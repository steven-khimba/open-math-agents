"""Finite reverse-prefix certificates for two charged unary arms."""

from functools import cache
from math import isqrt
from typing import NamedTuple


SIEVE_PRIMES = (
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
    43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
)
NONZERO_MASKS = tuple((1 << prime) - 2 for prime in SIEVE_PRIMES)
# Direct seed factor, available odd step product, rejection precision, peak.
CERTIFICATES = (
    (5, 5, 49, 122),
    (5, 25, 64, 1516),
    (5, 125, 77, 11882),
    (17, 17, 72, 294),
    (17, 289, 72, 1300),
)


class Arm(NamedTuple):
    shift: int
    last_marker: int
    residue_masks: tuple[int, ...]
    multiplier: int


@cache
def divisors(value):
    small = [divisor for divisor in range(1, isqrt(value) + 1)
             if value % divisor == 0]
    large = [value // divisor for divisor in reversed(small)
             if divisor * divisor != value]
    return tuple(small + large)


@cache
def predecessor_masks(masks, gap, multiplier):
    """Move backward over one edge, using only nonzero prime residues."""
    predecessors = []
    for prime, mask in zip(SIEVE_PRIMES, masks, strict=True):
        if multiplier % prime == 0:
            if not (mask & (1 << (prime - 1))):
                return None
            predecessors.append((1 << prime) - 2)
            continue

        inverse = pow(2, -gap, prime) * pow(multiplier, -1, prime)
        earlier = 0
        for residue in range(1, prime):
            if mask & (1 << residue):
                previous = (residue + 1) * inverse % prime
                if previous:
                    earlier |= 1 << previous
        if not earlier:
            return None
        predecessors.append(earlier)
    return tuple(predecessors)


def extend_arm(arm, marker, position, available):
    if not marker:
        yield arm
        return

    gap = position - arm.last_marker
    for step in divisors(available):
        masks = predecessor_masks(arm.residue_masks, gap, step)
        if masks is not None:
            multiplier = arm.multiplier * step
            yield Arm(arm.shift + (multiplier << position), position,
                      masks, multiplier)


def verify_case(seed, budget, precision, expected_peak):
    root = Arm(1, 0, NONZERO_MASKS, 1)
    states = [(root, root)]
    peak = 1
    for position in range(1, precision):
        extended = []
        modulus = 1 << (position + 1)
        for left, right in states:
            difference = ((seed * left.shift * right.shift - 1) >> position) & 1
            for left_marker in (0, 1):
                right_marker = difference ^ left_marker
                available = budget // (left.multiplier * right.multiplier)
                for new_left in extend_arm(left, left_marker, position, available):
                    remaining = budget // (new_left.multiplier * right.multiplier)
                    for new_right in extend_arm(right, right_marker, position, remaining):
                        assert (seed * new_left.shift * new_right.shift - 1) % modulus == 0
                        extended.append((new_left, new_right))
        states = extended
        peak = max(peak, len(states))
        if not states:
            assert position + 1 == precision
            assert peak == expected_peak
            return
    raise AssertionError(f"surviving prefix for seed {seed} and budget {budget}")


def main():
    for seed, budget, precision, peak in CERTIFICATES:
        verify_case(seed, budget, precision, peak)
        print(f"Seed {seed}, odd step budget {budget}: "
              f"zero survivors at {precision} bits (peak {peak}).", flush=True)


if __name__ == "__main__":
    main()
