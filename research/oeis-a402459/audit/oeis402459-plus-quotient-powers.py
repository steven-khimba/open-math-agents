"""Bound and check powers in (3**(g*r) ± 1)/(3**g ± 1), for fixed odd r."""

import argparse
import json
import math
from fractions import Fraction


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


def valuation_three(n):
    result = 0
    while n % 3 == 0:
        n //= 3
        result += 1
    return result


def floor_log_three(n):
    exponent = 0
    while n >= 3:
        n //= 3
        exponent += 1
    return exponent


def power_cutoff(degree, exponent, sign):
    order = degree // exponent
    coefficients = [Fraction(1)]
    for j in range(1, order + 1):
        coefficients.append(coefficients[-1] * (Fraction(-1, exponent) - j + 1) / j)
    denominator = math.lcm(*(c.denominator for c in coefficients))
    v_denominator = valuation_three(denominator)
    root_bound = denominator if sign == 1 else 2 * denominator
    coefficient_bound = root_bound + sum(abs(int(denominator * c)) for c in coefficients)
    loss = (exponent - 1) * v_denominator + valuation_three(exponent)
    gap = exponent * (order + 1) - degree
    bound = (floor_log_three(coefficient_bound**exponent) + exponent * loss) // gap + 1
    return max(2, bound, v_denominator + 1)


def integer_root(value, exponent):
    if exponent == 2:
        return math.isqrt(value)
    guess = 1 << ((value.bit_length() + exponent - 1) // exponent)
    while True:
        updated = ((exponent - 1) * guess + value // guess**(exponent - 1)) // exponent
        if updated >= guess:
            if not guess**exponent <= value < (guess + 1)**exponent:
                raise ValueError('integer root bound failed')
            return guess
        guess = updated


def quotient(g, r, sign):
    base = 3**g
    return (base**r + sign) // (base + sign)


def dyadic_exception(r):
    if not is_prime(r):
        return None
    s, remainder = 1, 3 % r
    seen = set()
    while remainder not in seen:
        if remainder == r - 1:
            primitive = quotient(2**(s - 1), r, 1) // r
            powers = [p for p in range(2, primitive.bit_length() + 1)
                      if is_prime(p) and integer_root(primitive, p)**p == primitive]
            return [s, powers]
        seen.add(remainder)
        remainder = remainder * remainder % r
        s += 1
    return None


def screen_multiplier(r, sign):
    degree = r - 1
    cutoffs = {p: power_cutoff(degree, p, sign)
               for p in range(2, max(3, degree) + 1) if is_prime(p)}
    powers = []
    for g in range(1, max(cutoffs.values())):
        value = quotient(g, r, sign)
        powers.extend([g, p] for p, cutoff in cutoffs.items()
                      if g < cutoff and integer_root(value, p)**p == value)
    return {'multiplier': r, 'sign': sign, 'cutoffs': cutoffs, 'powers': powers,
            'dyadic_correction': dyadic_exception(r) if sign == 1 else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('multipliers', type=int, nargs='+')
    parser.add_argument('--sign', type=int, choices=(-1, 1), default=1)
    args = parser.parse_args()
    if any(r < 3 or r % 2 == 0 for r in args.multipliers):
        parser.error('multipliers must be odd integers at least three')
    for r in args.multipliers:
        print(json.dumps(screen_multiplier(r, args.sign)), flush=True)


if __name__ == '__main__':
    main()
