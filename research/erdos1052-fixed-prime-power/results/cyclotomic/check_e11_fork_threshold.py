"""Verify the fork threshold for the terminal-deleted 3^11 Fermat forest."""

from fractions import Fraction

from check_three_pure_ray_gains import passes_prime_screen
from check_two_pure_ray_gains import is_prime


CHARGE_CAP = 7
CORE = {7, 17, 67, 83, 331, 661}
REQUIRED_LEAVES = {5, 11}


def allowed_label(p):
    return p not in CORE and (p > 2**120 or passes_prime_screen(p))


def neutral_starts(cutoff):
    return [
        (1 << exponent) - 1
        for exponent in range(3, 121)
        if is_prime(exponent)
        and (1 << exponent) - 1 > cutoff
        and allowed_label((1 << exponent) - 1)
    ]


def additional_reciprocal_mass(cutoff, free):
    neutral = sum((Fraction(1, p) for p in neutral_starts(cutoff)), Fraction(1, 2**119))
    best = [Fraction()] * (free + 1)
    for cost in range(1, free + 1):
        shift = 2 * 3**cost
        while shift - 1 <= cutoff:
            shift *= 2
        count = 0
        while count < free // cost:
            p = shift - 1
            if p not in REQUIRED_LEAVES and allowed_label(p):
                for remaining in range(free, cost - 1, -1):
                    best[remaining] = max(best[remaining], best[remaining - cost] + Fraction(1, p))
                count += 1
            shift *= 2
    return neutral + best[free]


def reciprocal_mass(cutoff):
    fixed_mass = sum((Fraction(1, p) for p in REQUIRED_LEAVES if p > cutoff), Fraction())
    return fixed_mass + additional_reciprocal_mass(cutoff, CHARGE_CAP - len(REQUIRED_LEAVES))


if __name__ == '__main__':
    r = Fraction(6561, 4096)
    delta = Fraction(1, 2**59)
    minimum_loss = (Fraction(6, 5) * delta - Fraction(1, 2**94)) / r
    assert minimum_loss > Fraction(74, 100)*delta
    y = 2**57
    z = 2**64
    low_neutral = len(neutral_starts(1)) - len(neutral_starts(y))
    assert low_neutral == 6
    low_coefficient = max(
        2*((low_neutral + charged) // 2) + Fraction(3, 2)*(CHARGE_CAP - charged)
        for charged in range(2, CHARGE_CAP + 1)
    )
    assert low_coefficient == Fraction(31, 2)
    high_mass = reciprocal_mass(y)
    omitted_bound = high_mass / 4 + high_mass**2 + low_coefficient / (z - 1)
    assert omitted_bound < minimum_loss
    assert omitted_bound < Fraction(56, 100)*delta
    print('Leaf labels at most 2^57; supplier label at most 2^64')
    print('Low neutral candidates:', low_neutral, 'low path coefficient:', low_coefficient)
    print('Omitted log gain < (56/100) * 2^-59')
    print('Required log gain > (74/100) * 2^-59')
