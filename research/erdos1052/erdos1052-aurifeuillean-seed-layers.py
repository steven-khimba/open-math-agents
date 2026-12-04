"""Exact small-index check for the two primitive Gaussian seed factors."""

from math import gcd, prod


def largest_prime_factor(n):
    largest = 1
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            largest = divisor
            n //= divisor
        divisor += 1
    return max(largest, n)


def check_small_indices():
    norms = {}
    exceptions = []
    for m in range(1, 256, 2):
        real_twice = 2**((m + 1) // 2)
        if m % 8 in (3, 5):
            real_twice = -real_twice

        proper_divisors = [d for d in norms if m % d == 0]
        layer = []
        for side, sign in enumerate((-1, 1)):
            half = 2**m + 1 + sign * real_twice
            previous = prod(norms[d][side] for d in proper_divisors)
            cyclotomic_norm, remainder = divmod(half, previous)
            assert remainder == 0
            layer.append(cyclotomic_norm)

        norms[m] = tuple(layer)
        largest = largest_prime_factor(m)
        cap = largest if largest % 4 == 1 else 1
        if min(layer) <= cap:
            exceptions.append((m, norms[m]))

    assert exceptions == [(1, (1, 5)), (3, (13, 1)), (5, (41, 5))]
    print("Both primitive factors verified for the 125 odd indices from 7 to 255.")


def check_signed_receivers():
    for prime in (7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        sign_twist = 1 if prime % 8 in (1, 7) else -1
        for depth in (1, 2, 3):
            lower_index = prime**(depth - 1)
            lower = 2**((lower_index - 1) // 2)
            upper = 2**((prime * lower_index - 1) // 2)
            shared = 2*lower*lower + 1 if prime % 8 in (5, 7) else 1
            outputs = []
            for sign in (-1, 1):
                numerator = 2*upper*upper + 2*sign*upper + 1
                denominator = 2*lower*lower + 2*sign*sign_twist*lower + 1
                layer, remainder = divmod(numerator, denominator)
                assert remainder == 0 and layer % 4 == 1
                output = (layer + 1) // 2
                assert output % shared == 0 and gcd(output // shared, shared) == 1
                assert output > shared
                outputs.append(output)
            assert gcd(*outputs) == shared
    print("Verified 30 signed receiver pairs.")


if __name__ == "__main__":
    check_small_indices()
    check_signed_receivers()
