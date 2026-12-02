"""Certify terminal abundance and root congruence bounds for powers of five."""

from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
from runpy import run_path


HORIZON = 48
DIRECTORY = Path(__file__).parent
COULD_BE_PRIME = run_path(str(DIRECTORY / 'erdos1052-pure-forest-gap.py'))['could_be_prime']


def terminal_candidates(max_charge, precision):
    # Keep every candidate below the numeric horizon or visible modulo 2**precision.
    rows = []
    for charge in range(max_charge + 1):
        odd_part = 5**charge
        ceiling = max(precision, HORIZON + 1 - odd_part.bit_length())
        for cost in range(1, ceiling):
            prime = (odd_part << cost) - 1
            if prime > 5 and prime % 3 == 1 and COULD_BE_PRIME(prime):
                rows.append((prime, cost, charge))
    return sorted(rows)


def terminal_tail(rows, threshold):
    # At dyadic layer j there are at most j+1 choices of the odd multiplier.
    beyond_horizon = Fraction(2 * (HORIZON + 2), 1 << HORIZON)
    return sum((Fraction(1, p + 1) for p, _, _ in rows if threshold <= p + 1 < 1 << HORIZON),
               beyond_horizon)


def phase_logarithm(precision):
    modulus, order = 1 << precision, 1 << (precision - 2)
    assert pow(5, order, modulus) == 1 and pow(5, order // 2, modulus) != 1
    step = isqrt(order)
    small_powers = {pow(5, index, modulus): index for index in range(step)}
    inverse_step = pow(5, -step, modulus)

    def phase(value):
        residue = (value if value % 4 == 1 else -value) % modulus
        for block in range((order + step - 1) // step):
            if residue in small_powers:
                return (block * step + small_powers[residue]) % order
            residue = residue * inverse_step % modulus
        raise AssertionError(value)

    return phase, order


def remaining_charge(costs, limit, order):
    # Initially the only option is a power of five at the roots.
    minimum = {root_charge: root_charge for root_charge in range(limit + 1)}
    for charge, phase in sorted(costs):
        updated = minimum.copy()
        for residue, spent in minimum.items():
            total = spent + charge
            if total <= limit:
                new_residue = (residue + phase) % order
                if total < updated.get(new_residue, limit + 1):
                    updated[new_residue] = total
        minimum = updated
    return minimum


def verify_star_screen(exponents, precision, cutoff_bits):
    limit = max(exponents)
    cutoff = 1 << cutoff_bits
    rows = terminal_candidates(limit, precision)
    phase, order = phase_logarithm(precision)
    small = [(p, charge, phase(p)) for p, _, charge in rows if p + 1 < cutoff]
    large = [(charge, phase(p)) for p, cost, charge in rows if p + 1 >= cutoff and cost < precision]
    tail = terminal_tail(rows, cutoff)
    minimum = remaining_charge(large, limit, order)

    ceilings = [Fraction(1)] * (len(small) + 1)
    for index in range(len(small) - 1, -1, -1):
        prime = small[index][0]
        ceilings[index] = ceilings[index + 1] * Fraction(prime + 1, prime)

    survivors, real_only = [], []
    states = 0
    phase_three = phase(3)
    for exponent in exponents:
        transfer = 5**exponent
        center = Fraction(3 * transfer, 1 << (transfer.bit_length() + 1))
        lower = (center - Fraction(1, 1 << 40)) * (1 - tail)
        stack = [(Fraction(1), 0, 0, phase_three)]
        real_possible = False
        while stack:
            abundance, index, charge, residue = stack.pop()
            states += 1
            if abundance >= center or abundance * ceilings[index] < lower:
                continue
            if index == len(small):
                real_possible = True
                if charge + minimum.get((-residue) % order, limit + 1) <= exponent:
                    survivors.append(exponent)
                    break
                continue
            prime, extra_charge, extra_phase = small[index]
            stack.append((abundance, index + 1, charge, residue))
            if charge + extra_charge <= exponent:
                stack.append((abundance * Fraction(prime + 1, prime), index + 1,
                              charge + extra_charge, (residue + extra_phase) % order))
        if real_possible:
            real_only.append(exponent)

    print(f'{precision} bits: {states:,} states, surviving exponents {survivors}.', flush=True)
    return survivors, real_only, states


def verify_small_internal_row():
    assert 5**100 > 1 << HORIZON
    rows = terminal_candidates(100, 1)
    assert len(rows) == 59
    abundance = Fraction(4, 3) * prod(Fraction(p + 1, p) for p, _, _ in rows)
    terminal_cap = abundance / (1 - terminal_tail(rows, 1 << HORIZON))
    assert terminal_cap < Fraction(128, 75)

    total_cap = Fraction(128, 75) * large_ancestor_cap(rows, 1 << 15)
    assert total_cap < Fraction(171, 100) / (1 + Fraction(1, 1 << 16))
    print('At mantissa at least 1.71 and binary exponent at least 16, an internal row is at most 32768.')
    verify_small_internal_paths(rows)


def large_ancestor_cap(rows, cutoff):
    small_terminals = 1 + sum(p + 1 < cutoff for p, _, _ in rows)
    log_cap = Fraction(2 * small_terminals, cutoff) + 2 * terminal_tail(rows, cutoff)
    return 1 / (1 - log_cap)


def parent_floor(child):
    return next((multiplier * child - 1 for multiplier in range(2, 32, 6)
                 if COULD_BE_PRIME(multiplier * child - 1)), 32 * child - 1)


def two_parent_cap(child):
    caps = []
    for multiplier in range(2, 32, 6):
        parent = multiplier * child - 1
        if COULD_BE_PRIME(parent):
            grandparent = parent_floor(parent)
            caps.append(Fraction(parent + 1, parent) * Fraction(grandparent + 1, grandparent))
    parent = 32 * child - 1
    caps.append(Fraction(parent + 1, parent) * Fraction(2 * parent, 2 * parent - 1))
    return max(caps)


def verify_small_internal_paths(rows):
    for ancestors, cutoff, mantissa in (
        (1, 1 << 15, Fraction(243, 125)),
        (2, 1 << 18, Fraction(1999, 1000)),
    ):
        ancestor_cap = Fraction(1)
        for prime, _, _ in rows:
            if prime >= cutoff:
                break
            if ancestors == 1:
                parent = parent_floor(prime)
                ancestor_cap *= Fraction(parent + 1, parent)
            else:
                ancestor_cap *= two_parent_cap(prime)
        simple_cap = Fraction(128, 75) * large_ancestor_cap(rows, cutoff) * ancestor_cap
        assert simple_cap < mantissa / (1 + Fraction(1, 1 << 16))
        print(f'Mantissa at least {mantissa} forces {ancestors + 1} consecutive internal rows <= {cutoff}.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    verify_small_internal_row()
    # The first budget bounds all exponents in the single charged star case.
    assert Fraction(3, 2) * (Fraction(1, 8) + Fraction(1, 64) + Fraction(8, 27)) < 1
    # The second bound uses only the harmonic estimate for all seed roots.
    assert Fraction(3, 2) * (Fraction(1, 1 << 80) + Fraction(46, 1 << 47)) < Fraction(1, 1 << 40)

    survivors, real_only, states = verify_star_screen(range(1, 101), 21, 30)
    assert (survivors, len(real_only), states) == ([61, 86], 23, 252669)
    survivors, real_only, states = verify_star_screen(survivors, 23, 32)
    assert (survivors, real_only, states) == ([], [61, 86], 51135)
