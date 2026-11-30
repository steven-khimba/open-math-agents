"""Exact modular sieve for squares whose entire ternary word is repeated."""

import argparse
import json
import math
from bisect import bisect_right


def smallest_possible_order(p, powers):
    lower = bisect_right(powers, p)
    return lower if lower % 2 else lower + 1


def repetition_prime_bound(total):
    powers = [1]
    while powers[-1] <= total:
        powers.append(3*powers[-1])
    lo, hi = 0, total + 1
    while hi - lo > 1:
        mid = (lo + hi)//2
        if mid * smallest_possible_order(mid, powers) <= total:
            lo = mid
        else:
            hi = mid
    return lo


def prime_flags(limit):
    flags = bytearray(b'\1') * (limit + 1)
    flags[:2] = b'\0\0'
    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            flags[p*p:limit + 1:p] = b'\0' * (1 + (limit - p*p)//p)
    return flags


def order_three(p, group_exponent, trial_primes):
    order = remainder = group_exponent
    for q in trial_primes:
        if q*q > remainder:
            break
        if remainder % q:
            continue
        while remainder % q == 0:
            remainder //= q
        while order % q == 0 and pow(3, order//q, p) == 1:
            order //= q
    if remainder > 1 and pow(3, order//remainder, p) == 1:
        order //= remainder
    return order


def divisors(n):
    for d in range(1, math.isqrt(n) + 1):
        if n % d == 0:
            yield d
            if d*d != n:
                yield n//d


def legendre_one(a, p):
    return pow(a % p, (p - 1)//2, p) == 1


def block_residue_possible(p, t, reference_orders):
    for q, order in reference_orders:
        if q == p or t % order == 0:
            continue
        base = pow(3, t % order, q)
        numerator = pow(base, p % order, q) - 1
        value = numerator * pow(p * (base - 1), -1, q) % q
        if value and not legendre_one(value, q):
            return False
    return True


def periodic_sieve(total, reference_limit):
    prime_bound = repetition_prime_bound(total)
    prime_limit = max(prime_bound, reference_limit)
    flags = prime_flags(prime_limit)
    trial_primes = [p for p in range(2, math.isqrt(prime_limit) + 1) if flags[p]]
    reference_orders = [(q, order_three(q, q - 1, trial_primes))
                        for q in range(5, reference_limit + 1, 2) if flags[q]]
    even_orders = [(q, d) for q, d in reference_orders if d % 2 == 0]

    odd_order_count = feasible_count = after_jacobi_count = 0
    after_jacobi = []
    surviving = []
    for p in range(25, prime_bound + 1, 24):
        if not flags[p]:
            continue
        odd_part = (p - 1)//((p - 1) & -(p - 1))
        if pow(3, odd_part, p) != 1:
            continue
        odd_order_count += 1
        order = order_three(p, odd_part, trial_primes)
        if p * order > total:
            continue
        feasible_count += 1
        if any(not legendre_one(1 + pow(3, a, p), p)
               for a in divisors((p - 1)*order//2)):
            continue
        after_jacobi_count += 1
        witness = next((q for q, d in even_orders
                        if (p - 1)*order % d == 0 and not legendre_one(p, q)), None)
        after_jacobi.append([p, order, witness])
        if witness is not None:
            continue
        for t in range(order, total//p + 1, 2*order):
            if block_residue_possible(p, t, reference_orders):
                surviving.append([p, t, p*t])

    return {'total_width_limit': total, 'prime_bound': prime_bound,
            'odd_order_primes': odd_order_count, 'order_feasible_primes': feasible_count,
            'after_jacobi_count': after_jacobi_count, 'after_jacobi': after_jacobi,
            'reference_prime_limit': reference_limit, 'surviving_prime_repeats': surviving}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('total_width_limit', type=int)
    parser.add_argument('--reference-limit', type=int, default=10000)
    args = parser.parse_args()
    if args.total_width_limit < 1 or args.reference_limit < 5:
        parser.error('require a positive total width and a reference limit of at least five')
    print(json.dumps(periodic_sieve(args.total_width_limit, args.reference_limit)))


if __name__ == '__main__':
    main()
