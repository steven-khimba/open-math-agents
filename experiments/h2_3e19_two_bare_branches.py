"""Screen two uncharged bare unary branches below a negative seed root."""

import argparse
from functools import lru_cache
from itertools import combinations
from math import prod

from sympy import isprime, primerange

from h2_3e19_support_replay import small_rows, v2


PRIMES = tuple(primerange(5, 74))
NONZERO = tuple((1 << prime) - 2 for prime in PRIMES)


@lru_cache(maxsize=131072)
def predecessor_mask(prime, multiplier, child_mask):
    """Keep possible nonzero source residues after one unary step."""
    mask = 0
    while child_mask:
        bit = child_mask & -child_mask
        child_mask -= bit
        residue = (multiplier * (bit.bit_length() - 1) - 1) % prime
        if residue:
            mask |= 1 << residue
    return mask


@lru_cache(maxsize=131072)
def branch(bits, residue):
    modulus = 1 << bits
    if residue == modulus - 1:
        # A dyadic cost at least bits is compatible with this residue.
        return NONZERO
    cost = v2(residue + 1)
    if cost % 2 == 0:
        return None
    child_residue = (residue + 1) >> cost
    child = branch(bits - cost, child_residue)
    power = 1 << cost
    # Keep a not-yet-certified large Mersenne prime as a relaxation.
    leaf = (child_residue == 1 and power - 1 > 4095
            and (isprime(power - 1) if cost < 64 else isprime(cost)))
    if child is None and not leaf:
        return None
    masks = []
    for index, prime in enumerate(PRIMES):
        multiplier = power % prime
        mask = predecessor_mask(prime, multiplier, child[index]) if child else 0
        if leaf and multiplier != 1:
            mask |= 1 << ((multiplier - 1) % prime)
        if not mask:
            return None
        masks.append(mask)
    return tuple(masks)


def possible_pair(bits, left, right, denominator):
    left_masks, right_masks = branch(bits, left), branch(bits, right)
    if left_masks is None or right_masks is None:
        return False
    for prime, lmask, rmask in zip(PRIMES, left_masks, right_masks):
        if denominator % prime and lmask.bit_count() == rmask.bit_count() == 1:
            lvalue = lmask.bit_length() - 1
            rvalue = rmask.bit_length() - 1
            if (2 * denominator * lvalue * rvalue - 1) % prime == 0:
                return False
    return True


def replay(denominator, max_bits):
    left = [1]
    root_inverse = pow(denominator, -1, 1 << max_bits)
    for bits in range(1, max_bits + 1):
        modulus = 1 << bits
        if bits > 1:
            left += [value + (modulus >> 1) for value in left]
        kept = []
        for value in left:
            right = (root_inverse * pow(value, -1, modulus)) % modulus
            # Either ordering has the same branch and root tests.
            if value <= right and possible_pair(bits, value, right, denominator):
                kept.append(value)
                if value < right:
                    kept.append(right)
        left = kept
        if not left:
            return bits, left
    return max_bits, left


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bits", type=int, default=128)
    children = parser.add_mutually_exclusive_group()
    children.add_argument("--single-small-child", action="store_true",
                          help="test exactly one prime through 4095 at the root")
    children.add_argument("--two-small-children", action="store_true",
                          help="test exactly two distinct such primes at the root")
    parser.add_argument("--input-range", type=int, nargs=2, metavar=("START", "STOP"),
                        help="half-open slice of the lexicographically ordered inputs")
    args = parser.parse_args()
    if args.bits < 1:
        parser.error("require positive precision")
    count = 2 if args.two_small_children else int(args.single_small_child)
    primes = [p for p, *_ in small_rows(4095)]
    inputs = list(combinations(primes, count))
    if args.input_range:
        start, stop = args.input_range
        if not 0 <= start < stop <= len(inputs):
            parser.error(f"require 0 <= start < stop <= {len(inputs)}")
        print(f"Inputs {start} through {stop - 1} of {len(inputs)}.", flush=True)
        inputs = inputs[start:stop]
    for payment in (1, 2, 3):
        survivors = []
        largest_closure = 0
        for small_children in inputs:
            bits, pairs = replay(3**payment * prod(small_children), args.bits)
            if pairs:
                survivors.append((small_children, len(pairs)))
            else:
                largest_closure = max(largest_closure, bits)
        if count:
            print(f"Payment {payment}: {len(survivors)} of {len(inputs)} inputs remain "
                  f"at {args.bits} bits. Largest closed precision {largest_closure}.",
                  flush=True)
            print(f"Surviving inputs and counts: {survivors}", flush=True)
        else:
            print(f"Payment {payment}, bits {bits}: {len(pairs)} ordered pairs.", flush=True)


if __name__ == "__main__":
    main()
