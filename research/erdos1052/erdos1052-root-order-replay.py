"""Finite arithmetic regression for the charged-root order restriction.

This checks prime/order/factor configurations, not complete unitary perfect
numbers and not the unrestricted proof in the accompanying note.
"""

from math import gcd, isqrt


def primes_below(limit):
    sieve = bytearray(b"\x01") * limit
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit - 1) + 1):
        if sieve[p]:
            sieve[p * p : limit : p] = b"\x00" * len(range(p * p, limit, p))
    return (p for p in range(2, limit) if sieve[p])


def order_two(p):
    value = 2 % p
    order = 1
    while value != 1:
        value = (2 * value) % p
        order += 1
    return order


def divisors(n):
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            yield d
            if d * d != n:
                yield n // d


def main():
    checked = 0
    for z in primes_below(20_000):
        if z == 2:
            continue
        order = order_two(z)
        if order % 2:
            continue
        t = order // 2
        assert (z - 1) % (2 * t) == 0
        odd_part = z + 1
        c0 = 0
        while odd_part % 2 == 0:
            c0 += 1
            odd_part //= 2
        assert c0 <= 2
        if t % 2 == 0:
            assert c0 == 1
        for m0 in divisors(odd_part):
            q = odd_part // m0
            assert gcd(m0, t) == gcd(q, t) == 1
            assert q * m0 * (1 if t % 2 == 0 else 2) >= t + 1
            checked += 1
    print(f"Verified {checked} prime/order/factor configurations for z < 20000")


if __name__ == "__main__":
    main()
