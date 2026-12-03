#!/usr/bin/env python3
"""Replay the small-gap residue screens for pure Fermat root chains."""

from collections import deque
from math import gcd, lcm, prod


GAP_FIVE_SCREENS = (
    (7, 11, 29, 31),
    (7, 23, 29, 37),
    (7, 11, 19, 23),
    (7, 11, 19, 29),
    (7, 19, 29, 31),
    (7, 11, 23, 31),
    (7, 19, 23, 29),
)


def order_of_two(prime):
    exponent = 1
    residue = 2 % prime
    while residue != 1:
        exponent += 1
        residue = 2 * residue % prime
    return exponent


def residue_graph(primes):
    modulus = prod(primes)
    orders = tuple(order_of_two(prime) for prime in primes)
    admissible = bytearray(b"\x01") * modulus
    for prime in primes:
        admissible[0:modulus:prime] = bytearray(modulus // prime)
        admissible[prime - 1:modulus:prime] = bytearray(modulus // prime)

    terminal = [0]
    partial_modulus = 1
    for prime, order in zip(primes, orders):
        local_terminal = [
            value
            for value in range(1, prime - 1)
            if all(
                (1 + pow(2, step, prime) * (value - 1)) % prime
                not in (0, prime - 1)
                for step in range(1, order + 1)
            )
        ]
        inverse = pow(partial_modulus, -1, prime)
        terminal = [
            state + partial_modulus * ((value - state) * inverse % prime)
            for state in terminal
            for value in local_terminal
        ]
        partial_modulus *= prime
    return modulus, orders, admissible, terminal


def surviving_classes(primes, gaps=(1, 5)):
    modulus, orders, admissible, terminal = residue_graph(primes)
    inverse_shifts = [pow(2, -gap, modulus) for gap in gaps]
    seen = bytearray(modulus)
    pending = deque()

    def enqueue(state):
        if admissible[state] and not seen[state]:
            seen[state] = 1
            pending.append(state)

    for state in terminal:
        for inverse in inverse_shifts[1:]:
            enqueue((state + 1) * inverse % modulus)
    while pending:
        state = pending.popleft()
        for inverse in inverse_shifts:
            enqueue((state + 1) * inverse % modulus)

    period = lcm(4, *orders)
    eligible = {exponent for exponent in range(1, period, 4) if gcd(exponent, period) == 1}
    survivors = {
        exponent for exponent in eligible if seen[(pow(2, exponent, modulus) - 1) % modulus]
    }
    return period, survivors, sum(seen)


def replay(maximum_gap, screens, expected):
    gaps = tuple(range(1, maximum_gap + 1, 4))
    summaries = [(primes, *surviving_classes(primes, gaps)) for primes in screens]
    common_period = 13860
    assert all(common_period % period == 0 for _, period, _, _ in summaries)
    combined = {k for k in range(1, common_period, 4) if gcd(k, common_period) == 1}
    assert len(combined) == 1440
    counts = []
    for primes, period, survivors, state_count in summaries:
        combined = {k for k in combined if k % period in survivors}
        counts.append(len(combined))
        print(maximum_gap, primes, period, state_count, len(combined))
    assert counts == expected


def main():
    replay(5, GAP_FIVE_SCREENS, [870, 838, 818, 809, 800, 795, 791])
    replay(9, GAP_FIVE_SCREENS[:2], [1050, 1026])
    replay(13, (GAP_FIVE_SCREENS[3], GAP_FIVE_SCREENS[6]), [1430, 1427])


if __name__ == "__main__":
    main()
