"""Replay the remaining large-seed check at a = 16 using exact integers."""

from math import gcd, isqrt


def roots_mod_prime(a, prime, exponent):
    """Roots of z**exponent == -1, with exponent a dyadic divisor of a."""
    if exponent == 1:
        return [prime - 1]
    generator = 2 ** (a // exponent)
    return [
        sign * generator**j % prime
        for sign in (-1, 1)
        for j in range(1, exponent, 2)
    ]


def lift_root(root, exponent, prime, depth):
    """Lift the simple root to its least nonnegative representative."""
    derivative = exponent * pow(root, exponent - 1, prime)
    inverse = pow(derivative, -1, prime)
    modulus = prime
    for _ in range(1, depth):
        next_modulus = modulus * prime
        error, remainder = divmod(pow(root, exponent, next_modulus) + 1, modulus)
        assert remainder == 0
        root += ((-error * inverse) % prime) * modulus
        modulus = next_modulus
    assert pow(root, exponent, modulus) == modulus - 1
    return root


def reduced_returns(a):
    prime = 2**a + 1
    assert all(prime % d for d in range(2, isqrt(prime) + 1))
    maximum_m = a + (a.bit_length() - 1) + 3
    for depth in range(1, maximum_m):
        upper = prime ** (depth + 1)
        exponent = 2
        # A possible odd base Q is at least prime/2, and Q**exponent < upper.
        while prime**exponent < 2**exponent * upper:
            dyadic_part = exponent & -exponent
            assert dyadic_part <= a
            assert gcd(exponent // dyadic_part, prime * (prime - 1)) == 1
            for root in roots_mod_prime(a, prime, dyadic_part):
                base = lift_root(root, dyadic_part, prime, depth)
                # The upper bound forces Q < prime**depth for exponent >= 2.
                if base % 2 and base**exponent < upper:
                    yield depth, exponent, base
            exponent += 1


if __name__ == "__main__":
    assert (2**32 + 1) % 641 == 0
    assert (2**64 + 1) % 274177 == 0
    returns = list(reduced_returns(16))
    assert returns == [(1, 2, 65281)], returns
    print(f"a = 16, possible reduced returns (n, F, Q) = {returns}")
