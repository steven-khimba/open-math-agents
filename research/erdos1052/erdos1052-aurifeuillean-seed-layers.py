"""Exact small-index check for the two primitive Gaussian seed factors."""

from math import prod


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


if __name__ == "__main__":
    check_small_indices()
