"""Exact carry graphs for rational sums of two late neutral prime rays."""

from math import gcd

from check_commensurate_prime_rays import branching_components


def phase_orbits(modulus, odd_denominator):
    phase_modulus = modulus * odd_denominator
    visited = set()
    for start in range(0, phase_modulus, 2):
        if start in visited or gcd(start, odd_denominator) != 1:
            continue
        orbit = [start]
        phase = 2 * start % phase_modulus
        while phase != start:
            orbit.append(phase)
            phase = 2 * phase % phase_modulus
        visited.update(orbit)
        yield orbit


def permitted(prefix):
    return prefix % 2 or prefix % 3 == 0 and prefix % 5 not in (3, 4)


def carry_graph(modulus, denominator, phases):
    graph = {
        (prefix, carry, phase): []
        for prefix in range(modulus)
        for carry in range(denominator)
        for phase in phases
        if permitted(prefix)
        and permitted(phase // denominator - prefix - (carry >= phase % denominator))
    }
    reverse = {state: [] for state in graph}
    for prefix, carry, phase in graph:
        for digit in (0, 1):
            carry_bit, next_carry = divmod(2 * carry + digit, denominator)
            target = ((2 * prefix + carry_bit) % modulus, next_carry,
                      2 * phase % (modulus * denominator))
            if target in graph:
                graph[prefix, carry, phase].append(target)
                reverse[target].append((prefix, carry, phase))
    return graph, reverse


def main():
    modulus = 30
    excluded_denominators = (3, 5, 9, 11, 15, 19, 23, 25, 27, 33, 35, 45, 49, 75, 81)
    for denominator in excluded_denominators:
        orbits = 0
        for orbit in phase_orbits(modulus, denominator):
            graph, reverse = carry_graph(modulus, denominator, orbit)
            assert next(branching_components(graph, reverse), None) is None
            orbits += 1
        print(f"Odd denominator {denominator}: no branching in any of {orbits} phase orbits.")


if __name__ == "__main__":
    main()
