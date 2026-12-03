"""Exact finite-sieve count of allowed continuation words of prime rays."""

from math import prod


def count(sieve, length):
    modulus = 3 * prod(sieve)
    transitions = []
    for residue in range(modulus):
        zero = 2 * residue % modulus
        one = (zero + 1) % modulus
        allow_zero = zero % 3 == 0 and all(
            zero % prime not in (prime - 1, prime - 2) for prime in sieve
        )
        transitions.append((zero, one, allow_zero))
    counts = [1] * modulus
    for _ in range(length):
        counts = [
            counts[one] + (counts[zero] if allow_zero else 0)
            for zero, one, allow_zero in transitions
        ]
    return max(counts)


def main():
    sieve = (5, 7, 11, 13)
    length = 150
    maximum = count(sieve, length)
    assert maximum == 357131554027602 < 2**50
    print(f"Signed sieve {sieve}: at most {maximum:,} paths in {length} bits (<2^50).")


if __name__ == "__main__":
    main()
