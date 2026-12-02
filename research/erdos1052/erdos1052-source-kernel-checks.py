#!/usr/bin/env python3
"""Replay the source-kernel abundance exclusions and width bounds."""

from fractions import Fraction
from math import lcm, prod


def odd_primes(limit):
    prime = [True] * (limit + 1)
    for base in range(2, limit + 1):
        if prime[base]:
            if base > 2:
                yield base
            for composite in range(base * base, limit + 1, base):
                prime[composite] = False


def valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def abundance(value):
    return Fraction(value + 1, value)


def square_options(limit, cutoff, three_capacity=None):
    tail = abundance(cutoff)
    states = {(cost, 0): tail**cost for cost in range(limit + 1)}
    for base in odd_primes(cutoff - 1):
        if base in (3, 5, 13, 17, 37, 109):
            continue
        options = [(1, 0, abundance(base**2))]
        successor = base + 1
        if successor % 5 and successor % 13:
            copies = valuation(successor, 3) if three_capacity is not None else 0
            options.append((valuation(successor, 2), copies, abundance(base)))
        updated = states.copy()
        for (used, incoming), factor in states.items():
            for cost, copies, gain in options:
                key = (used + cost, incoming + copies)
                if key[0] > limit:
                    continue
                if three_capacity is not None and key[1] > three_capacity:
                    continue
                updated[key] = max(updated.get(key, 0), factor * gain)
        states = updated
    return [max(factor for (used, _), factor in states.items() if used == cost)
            for cost in range(limit + 1)]


def check_a18_squares():
    target = Fraction(2**17, 17 * 37 * 109)
    independent = abundance(37) * abundance(109**4)
    optional = square_options(14, 5000)
    optional_with_simple_three = square_options(12, 5000, three_capacity=1)
    repeated_17 = independent * abundance(17**4)
    cases = {
        "17 repeated, 3 absent": repeated_17 * optional[14],
        "17 repeated, 3 simple": repeated_17 * abundance(3) * optional_with_simple_three[12],
        "17 repeated, 3 repeated": repeated_17 * abundance(3**3) * optional[13],
        "17 simple": independent * abundance(17) * abundance(3**3) * optional[13],
    }
    for branch, upper in cases.items():
        assert upper < target, branch
        print(f"a=18, {branch}: {upper} < {target}")


def row_options(base, restrictions, saturated, cutoff, tail):
    mandatory = base in restrictions
    floor, stride = restrictions.get(base, (1, 1))
    period = lcm(2, stride, *(prime - 1 for prime in saturated))
    for parity in (0, 1):
        if parity and base % 3 != 1:
            continue
        exponents = range(floor, floor + period, stride) if stride else (floor,)
        for exponent in exponents:
            if exponent % 2 != parity:
                continue
            if any(pow(base, exponent, prime) == prime - 1 for prime in saturated):
                continue
            value = base**exponent
            if value <= cutoff or mandatory:
                cost = valuation(base + 1, 2) if parity else 1
                yield cost, abundance(min(value, cutoff + 1)) / tail**cost
            break


def kernel_41_states(restrictions, saturated, budget, cutoff, tail):
    # Store maximum product divided by tail**cost, at exact cost and row-count parity.
    unreachable = (Fraction(0), Fraction(0))
    states = [(Fraction(1), Fraction(0)), *([unreachable] * budget)]
    for base in odd_primes(cutoff):
        if base in (3, 41):
            continue
        options = list(row_options(base, restrictions, saturated, cutoff, tail))
        if base in restrictions:
            assert options, base
            updated = [unreachable] * (budget + 1)
        elif options:
            updated = states.copy()
        else:
            continue
        for cost, gain in options:
            for used in range(cost, budget + 1):
                even, odd = states[used - cost]
                old_even, old_odd = updated[used]
                updated[used] = max(old_even, odd * gain), max(old_odd, even * gain)
        states = updated
    return states


def complete_with_tail(states, budget, parity, tail):
    powers = [tail**cost for cost in range(budget + 1)]
    upper = Fraction(0)
    for used, products in enumerate(states[:budget + 1]):
        for row_parity, product in enumerate(products):
            remaining = budget - used
            count = remaining - (remaining + row_parity - parity) % 2
            if count >= 0:
                upper = max(upper, product * powers[used + count])
    return upper


KERNEL_41_BRANCHES = [
    ({7: (2, 1), 19: (1, 1)}, (41,)),
    ({7: (1, 0), 19: (2, 1)}, (41, 7)),
    ({7: (1, 0), 19: (1, 0), 5: (4, 4)}, (41, 7, 19)),
    ({7: (1, 0), 19: (1, 0), 5: (2, 4), 13: (4, 4)}, (41, 7, 19)),
    ({7: (1, 0), 19: (1, 0), 5: (2, 4), 13: (2, 4), 17: (2, 2)}, (41, 7, 19)),
]


def check_kernel_41():
    cutoff = 4000
    max_a = 441
    tail = abundance(cutoff + 1)
    results = [
        (saturated, kernel_41_states(restrictions, saturated, max_a - 1, cutoff, tail))
        for restrictions, saturated in KERNEL_41_BRANCHES
    ]
    tested = []
    for m in range(1, max_a // 9 + 1, 2):
        if m % 3 == 0:
            continue
        a = 9 * m
        target = Fraction(2**(a - 1), 7 * ((2**a + 1) // 27))
        upper = max(
            complete_with_tail(states, a - 1, int(m % 3 == 2), tail)
            for saturated, states in results
            if not (m % 19 == 0 and 19 in saturated)
        )
        assert upper < target, a
        tested.append(a)
        # Exact rationals are used above. Round only for display.
        print(f"3^4,41 source, a={a}: complementary abundance <= {float(upper):.9f}")
    assert len(tested) == 17 and tested[-1] == max_a


def check_kernel_41_width():
    cutoff = 10000
    tail = abundance(cutoff + 1)
    widths = (491, 1091, 1388, 1069, 1011)
    for branch, (restrictions, saturated) in enumerate(KERNEL_41_BRANCHES):
        required = []
        optional = []
        for base in odd_primes(cutoff):
            if base in (3, 41):
                continue
            options = [factor for _, factor in row_options(
                base, restrictions, saturated, cutoff, Fraction(1)
            )]
            if base in restrictions:
                required.append(max(options))
            elif options:
                optional.append(max(options))

        optional.sort(reverse=True)
        # 475 outside rows give a >= 476 by cost, then a >= 477 by the seed class.
        for min_a, min_width in ((9, 475), (477, widths[branch])):
            target = Fraction(27, 14) * Fraction(2**min_a, 2**min_a + 1)
            slots = min_width - len(required) - 1
            upper = prod(required) * prod(optional[:slots])
            upper *= tail**max(0, slots - len(optional))
            assert upper < target, (branch, min_a)
        print(f"3^4,41 source, branch {branch + 1}: at least {widths[branch]} outside rows")


if __name__ == "__main__":
    check_a18_squares()
    check_kernel_41()
    check_kernel_41_width()
