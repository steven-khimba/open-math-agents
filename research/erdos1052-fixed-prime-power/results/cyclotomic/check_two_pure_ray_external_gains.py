"""Exact extensions to negative powers of 3 and selected external terminal factors."""

from fractions import Fraction

from check_two_pure_ray_gains import exclude_target, normalize_gain

EXPECTED = {
    1: (11009, 25, 15, 103, 70859, 10),
    7: (25309, 23, 10, 175, 51841, 7),
    11: (16613, 26, 9, 232, 13455, 7),
    13: (34825, 24, 13, 278, 131221, 10),
    17: (35448, 22, 13, 470, 66396, 11),
}


def main():
    for factor, expected in EXPECTED.items():
        exponents = range(-19, 0) if factor == 1 else range(-19, 20)
        counts = [0] * len(expected)
        for exponent in exponents:
            gain = normalize_gain(factor * Fraction(3)**exponent)
            result = exclude_target(gain)
            counts[0] += result[0]
            for index in range(1, len(counts)):
                counts[index] = max(counts[index], result[index])
        assert tuple(counts) == expected
        count, depth, width, first, second, shadow = counts
        print(
            f"factor {factor}: excluded {count:,} pairs by depth {depth}, width {width}; "
            f"first≤{first}, second≤{second}, shadow depth≤{shadow}."
        )


if __name__ == "__main__":
    main()
