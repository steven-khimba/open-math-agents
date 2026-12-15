"""Screen negative Fermat seed roots below a fixed supply cutoff."""

import argparse
from math import gcd, prod


WHEEL = prod((3, 5, 7, 11, 13, 17, 19, 23, 29, 31))


def possible_negative_factors(height, cutoff):
    stride = 1 << (height + 2)
    # A prime factor q of F_height has this stride, and q = 2 mod 3
    # requires the multiplier to be the inverse of the stride mod 3.
    first = pow(stride, -1, 3)
    for multiplier in range(first, (cutoff - 1) // stride + 1, 3):
        candidate = stride * multiplier + 1
        if gcd(candidate, WHEEL) != 1:
            continue
        residue = 2
        for _ in range(height):
            residue = residue * residue % candidate
        if residue == candidate - 1:
            yield candidate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-height", type=int, default=204)
    parser.add_argument("--cutoff-power", type=int, default=224)
    args = parser.parse_args()
    if not 3 <= args.min_height <= args.cutoff_power - 3:
        parser.error("require 3 <= min-height <= cutoff-power - 3")
    cutoff = 1 << args.cutoff_power
    for height in range(args.min_height, args.cutoff_power - 2):
        candidates = list(possible_negative_factors(height, cutoff))
        print(f"Height {height}: {len(candidates)} candidates {candidates}", flush=True)


if __name__ == "__main__":
    main()
