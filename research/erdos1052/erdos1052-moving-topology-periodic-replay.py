from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
from random import Random

from sympy import isprime, primerange


def apply_word(multipliers, repeats, endpoint):
    value = endpoint
    for _ in range(repeats):
        for multiplier in reversed(multipliers):
            value = multiplier * value - 1
    return value


def affine_data(multipliers):
    return prod(multipliers), sum(prod(multipliers[:j]) for j in range(len(multipliers)))


def approximate(multipliers, repeats, endpoint, threshold):
    a, b = affine_data(multipliers)
    power = a**repeats
    if endpoint >= threshold:
        return Fraction(power * endpoint), "high endpoint", 1
    high_indices = [j for j, letter in enumerate(multipliers) if letter >= threshold]
    if not high_indices:
        return power * (endpoint - Fraction(b, a - 1)), "low word", a - 1
    suffix = multipliers[high_indices[-1] + 1:]
    b0 = sum(Fraction(1, prod(suffix[j:])) for j in range(len(suffix)))
    return power * (endpoint - b0), "low suffix", prod(suffix)


counts = Counter()
rng = Random(1052)
for _ in range(4000):
    word = tuple(2 * rng.randint(1, 200) for _ in range(rng.randint(1, 8)))
    repeats = rng.randint(1, 4)
    endpoint = 2 * rng.randint(1, 200) + 1
    a, b = affine_data(word)
    assert 0 < b <= a - 1
    value = apply_word(word, repeats, endpoint)
    assert value == a**repeats * (endpoint - Fraction(b, a - 1)) + Fraction(b, a - 1)
    for threshold in (4, 17, 100, 301, 500, 60_000):
        if value < threshold:
            continue
        approximation, case, denominator = approximate(word, repeats, endpoint, threshold)
        assert denominator % approximation.denominator == 0
        ratio = approximation / value
        assert Fraction(1) - Fraction(3, threshold) <= ratio <= Fraction(1) + Fraction(3, threshold)
        counts[case] += 1
assert set(counts) == {"high endpoint", "low word", "low suffix"}
for v, word in product(primerange(3, 10_000), ((2, 4), (4, 2), (2, 8), (8, 2))):
    values = [int(v)]
    for letter in reversed(word * 2):
        values.append(letter * values[-1] - 1)
    if all(isprime(q) for q in values):
        assert values[-1] == apply_word(word, 2, int(v))
        print("Prime two-period witness", word, values)
        break
print("Exact periodic replay:", dict(counts))
