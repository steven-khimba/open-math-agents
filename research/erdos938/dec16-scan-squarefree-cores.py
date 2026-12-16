"""Exhaust the two-square candidates within the specified (x, D) rectangle."""

import argparse
from math import isqrt


def possible_cores(limit):
    eligible = bytearray(b"\x01") * (limit + 1)
    for divisor in range(2, isqrt(limit) + 1):
        square = divisor**2
        eligible[square::square] = b"\x00" * (limit // square)
    # Any odd divisor congruent to 3 or 5 mod 8 has Jacobi symbol (2/d)=-1.
    # Such a divisor cannot divide a number of the form x^2-2.
    for divisor in range(3, limit + 1, 2):
        if eligible[divisor] and divisor % 8 in (3, 5):
            eligible[divisor::divisor] = b"\x00" * (limit // divisor)
    return (core for core in range(7, limit + 1, 8) if eligible[core])


def candidates(core, maximum_x):
    radicand = core**3
    integer_part = isqrt(radicand)
    offset, denominator, digit = 0, 1, integer_part
    older_numerator, numerator = 0, 1
    older_denominator, convergent_denominator = 1, 0
    while True:
        older_numerator, numerator = numerator, digit * numerator + older_numerator
        older_denominator, convergent_denominator = (
            convergent_denominator,
            digit * convergent_denominator + older_denominator,
        )
        if numerator > maximum_x:
            return
        if numerator**2 - radicand * convergent_denominator**2 == 2:
            yield numerator, core, convergent_denominator
        offset = denominator * digit - offset
        denominator = (radicand - offset**2) // denominator
        digit = (integer_part + offset) // denominator


def first_small_intruder(x, main_core, intruder_cores):
    lower, upper = (x - 2) ** 2, x**2 - 2
    for core in intruder_cores:
        if core == main_core:
            continue
        square_coefficient = isqrt((upper - 1) // core**3)
        if square_coefficient**2 * core**3 > lower:
            return core
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("maximum_core", type=int)
    parser.add_argument("maximum_x", type=int)
    args = parser.parse_args()
    if args.maximum_core < 7 or args.maximum_x < 3:
        parser.error("require maximum_core >= 7 and maximum_x >= 3")

    intruder_cores = [
        core for core in range(2, 5001)
        if all(core % j**2 != 0 for j in range(2, isqrt(core) + 1))
    ]
    hits = []
    checked = 0
    for core in possible_cores(args.maximum_core):
        hits.extend(candidates(core, args.maximum_x))
        checked += 1
    print(f"Checked {checked} admissible cores, found {len(hits)} candidates.")
    for x, core, coefficient in sorted(hits):
        intruder = first_small_intruder(x, core, intruder_cores)
        outcome = f"intruder core {intruder}" if intruder else "survives small-core screen"
        print(f"x={x} D={core} a={coefficient} {outcome}")


if __name__ == "__main__":
    main()
