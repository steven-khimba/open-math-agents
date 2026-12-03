"""Exact replays for the rolling binary ledger and its signed-digit budget."""

from math import gcd
from random import Random


def digit_sum(number):
    return sum(
        (-1)**index
        for index in range(number.bit_length())
        if number & (1 << index)
    )


def weight(number):
    return bin(number).count("1")


def period(modulus):
    value = 2 % modulus
    length = 1
    while value != 1:
        value = 2 * value % modulus
        length += 1
    return length


def replay(random, persistent):
    coefficient = random.choice([1, 3, 5, 9])
    deficit = random.randrange(1, 12 * persistent, 2)
    modulus = persistent // gcd(deficit, persistent)
    if modulus == 1:
        return 0
    length = period(modulus)
    if length % 2:
        return 0
    phase = deficit % persistent
    period_sum = 0
    for bit_position in range(1, length + 1):
        bit, phase = divmod(2 * phase, persistent)
        period_sum += (-1)**bit_position * bit
    assert phase == deficit % persistent
    if length % 4 == 2 and pow(2, length // 2, modulus) == modulus - 1:
        assert period_sum % 2
        if modulus % 3:
            assert period_sum % 3 == 0 and abs(period_sum) >= 3

    accumulated = 0
    values = []
    carry_weights = [weight(deficit // persistent)]
    shifts = []
    exact_sum = 0
    for _ in range(random.randrange(1, 101)):
        shift = random.randrange(1, 10)
        expanded = deficit << shift
        maximum = (expanded - 1) // (coefficient * persistent)
        if maximum < 1:
            break
        multiplier = random.randrange(1, maximum + 1, 2)
        value = coefficient * multiplier
        new_deficit = expanded - persistent * value
        old_quotient, old_remainder = divmod(deficit, persistent)
        quotient, remainder = divmod(new_deficit, persistent)
        block, expected = divmod(old_remainder << shift, persistent)
        assert remainder == expected
        assert block == value + quotient - (old_quotient << shift)
        assert abs(digit_sum(block) - digit_sum(value)) <= 2 * (
            weight(quotient) + weight(old_quotient)
        )
        deficit = new_deficit
        accumulated += shift
        exact_sum += (-1)**accumulated * digit_sum(block)
        values.append(digit_sum(value))
        carry_weights.append(weight(quotient))
        shifts.append(shift)
    if not values:
        return 0

    groups = 1 + sum(shift % 2 == 0 for shift in shifts[1:])
    variation = sum(abs(left - right) for left, right in zip(values, values[1:]))
    carry_cost = 4 * sum(carry_weights[1:-1]) + 2 * (
        carry_weights[0] + carry_weights[-1]
    )
    direct_bound = groups * max(map(abs, values)) + variation + carry_cost
    assert abs(exact_sum) <= direct_bound
    truncation_cost = length if accumulated % length else 0
    assert (accumulated // length) * abs(period_sum) <= direct_bound + truncation_cost
    return len(values)


def main():
    random = Random(1052)
    totals = [
        replay(random, random.choice([5, 11, 19, 43, 55, 209, 473, 817, 8987]))
        for _ in range(1600)
    ]
    assert [period(prime) for prime in [11, 19, 43]] == [10, 18, 14]
    print(f"{sum(count > 0 for count in totals)} rolling intervals, "
          f"{sum(totals)} exact cut transitions")


if __name__ == "__main__":
    main()
