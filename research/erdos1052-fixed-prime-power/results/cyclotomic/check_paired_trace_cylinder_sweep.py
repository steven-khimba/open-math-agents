"""Exact rational tests for the coupled floor-sum rule and run transitions."""

from fractions import Fraction
from random import Random


def floor(value):
    return value.numerator // value.denominator


def verify_complementary_prefixes():
    random = Random(1052)
    checks = 0
    for _ in range(500):
        depth = random.randrange(1, 16)
        precision = 3 * depth + random.randrange(20, 45)
        trace = Fraction(random.randrange(7, 16) * 2**depth + 3, 2**depth)
        product = Fraction(random.randrange(2, 8), random.choice([1, 3, 5]))
        denominator = (1 << (precision + 6)) - 1
        left = denominator
        right = floor(trace * denominator)
        while left + 1 < right:
            middle = (left + right) // 2
            x = Fraction(middle, denominator)
            if x + product / x <= trace:
                left = middle
            else:
                right = middle
        numerator = random.choice([left, right])
        x = Fraction(numerator, denominator)
        y = product / x
        if not abs(x + y - trace) <= Fraction(1, 1 << precision):
            continue
        even_denominator = product.denominator & (-product.denominator)
        odd_denominator = product.denominator // even_denominator
        for position in range(depth + 1, precision // 2 + 1):
            if 2 ** (precision - 2 * position) <= odd_denominator * (x + y + 1):
                continue
            scaled_x = x * (1 << position)
            scaled_y = y * (1 << position)
            if scaled_x.denominator == 1 or scaled_y.denominator == 1:
                continue
            assert floor(scaled_x) + floor(scaled_y) == (trace * (1 << position)) - 1
            checks += 1
    return checks


def switch_table(prime):
    allowed = set(range(prime - 2))
    table = {residue: [] for residue in sorted(allowed)}
    for residue in allowed:
        for length in range(2, prime, 2):
            if any((pow(2, index, prime) * residue) % prime not in allowed
                   for index in range(length)):
                break
            successor = (-2 - pow(2, length, prime) * residue) % prime
            if successor in allowed:
                table[residue].append((successor, length))
    return table


def main():
    checks = verify_complementary_prefixes()
    assert checks > 1000
    assert all(not edges for edges in switch_table(5).values())
    assert switch_table(11) == {
        0: [], 1: [(5, 2), (4, 4)], 2: [(1, 2)],
        3: [(8, 2), (5, 4), (4, 6)], 4: [(4, 2)], 5: [],
        6: [(7, 2), (1, 4)], 7: [(3, 2), (7, 4), (1, 6)], 8: [],
    }
    print(f"{checks} exact complementary prefix positions; switch tables modulo 5 and 11")


if __name__ == "__main__":
    main()
