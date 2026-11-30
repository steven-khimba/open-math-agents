"""Screen widths 2**s times an odd prime, conditional on prime primitive part."""

import argparse
import json
import math
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


def open_square_interval(lower, upper):
    """Return positive k with lower < k**2 < upper."""
    return range(math.isqrt(lower.numerator // lower.denominator) + 1,
                 math.isqrt((upper.numerator - 1) // upper.denominator) + 1)


def multiplicative_order(base, modulus, prime_divisors):
    if modulus == 1:
        return 1
    order = modulus
    for prime in prime_divisors[modulus]:
        order = order // prime * (prime - 1)
    for prime in prime_divisors[order]:
        while order % prime == 0 and pow(base, order // prime, modulus) == 1:
            order //= prime
    return order


def excluded_neighbourhood(value):
    """Return a positive radius of a forbidden interval around a unit square."""
    if value > Fraction(1, 2):
        return value - Fraction(1, 2)
    numerator, denominator = value.as_integer_ratio()
    if denominator % 3 == 0 or numerator % 3 != denominator % 3:
        raise ValueError('the limit is not a 3-adic unit square')
    remainder = numerator
    prefix = 0
    precision = 1
    while True:
        digit, remainder = divmod(3 * remainder, denominator)
        prefix = 3 * prefix + digit
        precision *= 3
        if digit == 2:
            return min(value - Fraction(prefix, precision),
                       Fraction(prefix + 1, precision) - value)
        if remainder == numerator:
            raise ValueError('a full ternary period contradicts the unit square condition')


def stable_exponent_cutoff(base, a, k):
    plus = Fraction(k, a)
    minus = Fraction(a, 2 * k)
    leading, constant = (plus - minus) / 2, (plus + minus) / 2
    radius = excluded_neighbourhood(leading**2)
    error_constant = 2 * abs(leading) * constant + constant**2
    cutoff = 0
    bound = 1
    while bound * radius <= error_constant:
        bound *= base
        cutoff += 1
    return cutoff


def finite_prime_screen(power, audit, max_divisors):
    base = 3**(2**(power - 1))
    a = base + 1
    h = a // 2
    low_ratio = Fraction(2, a*a)
    high_ratio = low_ratio * Fraction(base**3 + 1, base**3 - 1)
    intervals = (open_square_interval(4 / high_ratio, 6 / low_ratio),
                 open_square_interval(1 / (6 * high_ratio), 1 / (4 * low_ratio)))
    limit = max(a, *(interval.stop for interval in intervals))
    _, prime_divisors = audit.divisor_tables(limit)
    is_prime = lambda q: q >= 2 and prime_divisors[q] == [q]

    exceptions = set(prime_divisors[a]) - {2}
    possible = set(exceptions)
    stable = []
    for interval in intervals:
        for k in interval:
            if k % 3 == 0:
                continue
            order = multiplicative_order(base, k // math.gcd(k, h), prime_divisors)
            if order == 1:
                cutoff = stable_exponent_cutoff(base, a, k)
                stable.append([k, cutoff])
                if cutoff > limit:
                    raise ValueError(f'digit cutoff exceeds the prime table at k={k}')
                possible.update(q for q in range(3, cutoff, 2) if is_prime(q))
            elif order % 2 and is_prime(order):
                possible.add(order)

    checks = []
    pending = []
    for q in sorted(possible):
        total_width = (2**power) * q
        t = base**q
        correction = q if q in exceptions else 1
        repunit = (t*t - 1) // 2
        p = (t + 1) // (a * correction)
        cofactor = h * correction * (t - 1)
        if p * cofactor != repunit:
            raise ValueError(f'bad primitive part at width {total_width}')
        if p == 1:
            continue
        result, candidates, roots = audit.screen_width(total_width, repunit, p, cofactor,
                                                       max_divisors)
        checks.append([q, result, candidates])
        if result not in {'size', 'factor interval'}:
            pending.append([q, result, roots])
    return {'s': power, 'stable': stable, 'checks': checks, 'pending': pending}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('powers', nargs='+', type=int)
    parser.add_argument('--max-divisors', type=int, default=1_000_000)
    args = parser.parse_args()
    if min(args.powers) <= 0 or args.max_divisors < 0:
        parser.error('powers must be positive and the divisor limit nonnegative')

    source = Path(__file__).with_name('oeis402459-primitive-total-width-audit.py')
    spec = spec_from_file_location('primitive_total_width', source)
    audit = module_from_spec(spec)
    spec.loader.exec_module(audit)
    for power in args.powers:
        print(json.dumps(finite_prime_screen(power, audit, args.max_divisors)), flush=True)


if __name__ == '__main__':
    main()
