"""Exclude total ternary widths whose primitive repunit part is prime."""

import argparse
import json
import math
import subprocess


def divisor_tables(limit):
    divisors = [[] for _ in range(limit + 1)]
    prime_divisors = [[] for _ in range(limit + 1)]
    for d in range(1, limit + 1):
        prime = d > 1 and len(divisors[d]) == 1
        for n in range(d, limit + 1, d):
            divisors[n].append(d)
            if prime:
                prime_divisors[n].append(d)
    return divisors, prime_divisors


def has_order(p, order, prime_divisors):
    return pow(3, order, p) == 1 and all(
        pow(3, order // q, p) != 1 for q in prime_divisors[order]
    )


def primitive_parts(limit):
    divisors, prime_divisors = divisor_tables(limit)
    repunits = [(3**n - 1) // 2 for n in range(limit + 1)]
    cyclotomic = [0, 2]
    for n in range(2, limit + 1):
        repunit = repunits[n]
        lower_product = math.prod(cyclotomic[d] for d in divisors[n][:-1])
        phi, remainder = divmod(2 * repunit, lower_product)
        if remainder:
            raise ValueError(f'cyclotomic division failed at {n}')
        cyclotomic.append(phi)
        if n == 2:
            continue

        q = prime_divisors[n][-1]
        q_free_part = n
        while q_free_part % q == 0:
            q_free_part //= q
        remove_q = (q == 2 or q > 3 and has_order(q, q_free_part, prime_divisors))
        primitive, remainder = divmod(phi, q if remove_q else 1)
        if remainder:
            raise ValueError(f'cyclotomic correction failed at {n}')

        shortened = math.lcm(*(repunits[n // p] for p in prime_divisors[n]))
        nonprimitive = shortened // (shortened & -shortened) * (repunit & -repunit)
        if q > 3 and remove_q:
            nonprimitive *= q
        if primitive * nonprimitive != repunit:
            raise ValueError(f'independent repunit decomposition differed at {n}')
        yield n, repunit, primitive, nonprimitive


def certified_prime_widths(parts):
    script = '\n'.join(
        f'if(ispseudoprime({p}),print({n}," ",isprime({p},2)))'
        for n, _, p, _ in parts
    )
    result = subprocess.run(['gp', '-fq', '-s', '128000000'], input=script,
                            capture_output=True, text=True, check=True)
    if result.stderr:
        raise RuntimeError(result.stderr)
    return {int(n) for n, prime in map(str.split, result.stdout.splitlines()) if prime == '1'}


def ternary_binary_width(value):
    width = 0
    while value:
        value, digit = divmod(value, 3)
        if digit == 2:
            return 0
        width += 1
    return width


def screen_width(n, repunit, p, nonprimitive, max_divisors):
    if p * p >= 6 * repunit:
        return 'size', 0, []

    in_larger = range(math.isqrt(4 * nonprimitive // p) + 1,
                      math.isqrt((6 * nonprimitive - 1) // p) + 1)
    in_smaller = range(math.isqrt(nonprimitive // (6 * p)) + 1,
                       math.isqrt((nonprimitive - 1) // (4 * p)) + 1)
    candidates = sum(max(0, interval.stop - interval.start)
                     for interval in (in_larger, in_smaller))
    if candidates > max_divisors:
        return 'unresolved interval', candidates, []

    survivors = []
    for prime_in_larger, interval in [(True, in_larger), (False, in_smaller)]:
        for k in interval:
            other, remainder = divmod(nonprimitive, k)
            if remainder:
                continue
            d, e = (other, p * k) if prime_in_larger else (p * k, other)
            if not 4 * d < e < 6 * d or d * e != repunit:
                raise ValueError(f'invalid factor pair at {n}')
            difference = e - d
            if difference % 2 == 0 and ternary_binary_width((difference // 2) ** 2) == n:
                survivors.append(difference // 2)
    return 'factor interval' if not survivors else 'candidate', candidates, survivors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lower', type=int)
    parser.add_argument('upper', type=int)
    parser.add_argument('--max-divisors', type=int, default=100_000)
    args = parser.parse_args()
    if not 3 <= args.lower <= args.upper or args.max_divisors < 0:
        parser.error('require 3 <= lower <= upper and a nonnegative divisor limit')
    parts = [part for part in primitive_parts(args.upper) if part[0] >= args.lower]
    prime_widths = certified_prime_widths(parts)
    for n, repunit, p, nonprimitive in parts:
        if n in prime_widths:
            result, candidates, survivors = screen_width(
                n, repunit, p, nonprimitive, args.max_divisors
            )
            print(json.dumps([n, result, candidates, survivors]))


if __name__ == '__main__':
    main()
