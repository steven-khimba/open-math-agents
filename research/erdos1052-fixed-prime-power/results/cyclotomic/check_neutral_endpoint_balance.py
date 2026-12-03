"""Exhaustive small checks for the signed weight and run endpoint identities."""

from collections import Counter
from fractions import Fraction
from itertools import product


def signed_weight_ball(radius: int, max_bit: int) -> dict[int, int]:
    steps = [sign * (1 << bit) for bit in range(max_bit + 1) for sign in (-1, 1)]
    distances = {0: 0}
    frontier = {0}
    for distance in range(1, radius + 1):
        frontier = {value + step for value in frontier for step in steps} - distances.keys()
        distances.update(dict.fromkeys(frontier, distance))
    return distances


def main() -> None:
    # A shorter representation can be taken to have distinct exponents:
    # opposite terms cancel and equal signs carry with a saving. With at
    # most r distinct terms and maximum exponent b its magnitude is at
    # least 2**(b-r+1). For the targets below b <= 19 therefore suffices
    # to detect any shorter representation of either sign and parity.
    distances = signed_weight_ball(radius=7, max_bit=19)
    checked_weights = 0
    for coefficients in product((-1, 0, 1), repeat=7):
        leaf_sum = sum(coefficient * 4**leaf for leaf, coefficient in enumerate(coefficients))
        number_of_leaves = sum(coefficient != 0 for coefficient in coefficients)
        for scale in (-2, -1, 1, 2):
            assert distances[scale * leaf_sum] == number_of_leaves
            checked_weights += 1

    checked_runs = 0
    for mask in range(1, 1 << 10):
        spans = [position for position in range(10) if mask & (1 << position)]
        endpoints: Counter[int] = Counter()
        for index, span in enumerate(spans):
            if index == 0 or span > spans[index - 1] + 1:
                endpoints[span] += 2
            if index == len(spans) - 1 or spans[index + 1] > span + 1:
                endpoints[span] -= 1
        first_order = sum(Fraction(1, 1 << span) for span in spans)
        compressed = sum(Fraction(weight, 1 << span) for span, weight in endpoints.items())
        assert first_order == compressed
        checked_runs += 1

    print(f"Exact signed-weight checks: {checked_weights}")
    print(f"Exact run compression checks: {checked_runs}")


if __name__ == "__main__":
    main()
