"""Replay whole-phase H2 exclusions from forced simple-prime collisions."""
from collections import Counter
from functools import cache
from math import isqrt


BOUND = 1_000_000
EXPECTED_COLLISIONS = (146, 191, 147, 174, 140, 146, 138, 157, 75, 71, 71, 84, 57)
EXPECTED_SEED_EXCLUSIONS = (44, 8, 14, 0, 2, 2, 0, 1, 1, 1, 0, 0, 0)
EXPECTED_PHASE_RESTRICTIONS = (1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0)


def odd_primes(bound):
    prime = bytearray(b"\x01") * (bound + 1)
    prime[:2] = b"\x00\x00"
    for p in range(2, isqrt(bound) + 1):
        if prime[p]:
            prime[p*p::p] = b"\x00" * ((bound - p*p) // p + 1)
    return [p for p in range(3, bound + 1, 2) if prime[p]]


def forced_demand(repeated_base, roots, successor):
    demand = Counter()
    pending = list(roots)
    while pending:
        prime = pending.pop()
        if prime == repeated_base:
            continue
        demand[prime] += 1
        if demand[prime] > 1:
            return prime, demand
        pending.extend(successor(prime))
    return None, demand


def main():
    primes = odd_primes(BOUND)
    bases = [p for p in primes if p < 1269]
    assert len(bases) == 204

    @cache
    def successor(p):
        value = p + 1
        value //= value & -value
        factors = []
        for q in primes:
            if q*q > value:
                break
            while value % q == 0:
                factors.append(q)
                value //= q
        if value > 1:
            factors.append(value)
        return tuple(factors)

    possible_seed_exceptions = {
        z: phase
        for z in bases if z % 3 == 2
        for phase in range(1, (z - 1).bit_length() - 1)
        if pow(2, 1 << phase, z) == z - 1
    }
    assert possible_seed_exceptions == {5: 1, 17: 2, 257: 3, 641: 5}

    observed = []
    seed_exclusions = []
    phase_restrictions = []
    for phase in range(len(EXPECTED_COLLISIONS)):
        roots = {z: [] for z in bases}
        if phase == 0:
            roots = {z: successor(z) for z in bases}
        else:
            layer_exponent = 1 << phase
            for p in primes:
                if (p - 1) % (2 * layer_exponent):
                    continue
                for z in bases:
                    if pow(z, layer_exponent, p) == p - 1:
                        roots[z].append(p)

        closures = {z: forced_demand(z, roots[z], successor) for z in bases}
        collisions = sum(collision is not None for collision, _ in closures.values())
        with_three = {
            z for z, (collision, demand) in closures.items()
            if collision is None and demand[3] > 0
        }
        excluded_by_seed = with_three.difference(possible_seed_exceptions)
        restricted_by_seed = with_three.intersection(possible_seed_exceptions)
        observed.append(collisions)
        seed_exclusions.append(len(excluded_by_seed))
        phase_restrictions.append(len(restricted_by_seed))
        if phase == 0:
            still_possible = tuple(
                z for z, (collision, _) in closures.items()
                if collision is None and z not in excluded_by_seed
            )
            assert still_possible == (
                3, 5, 7, 13, 31, 61, 103, 127, 223, 433, 487, 823, 853, 991,
            )
        if phase == 1:  # 90, repeated part 3^2
            assert closures[3][0] is None and 3 not in with_three
        if phase == 2:  # Wall's number, repeated part 5^4
            assert closures[5][0] is None and 5 not in excluded_by_seed
        print(f"v2(e)={phase:2d}: {collisions:3d} collision exclusions; "
              f"{len(excluded_by_seed):2d} seed exclusions; "
              f"{len(restricted_by_seed)} binary-phase restrictions", flush=True)
    assert tuple(observed) == EXPECTED_COLLISIONS
    assert tuple(seed_exclusions) == EXPECTED_SEED_EXCLUSIONS
    assert tuple(phase_restrictions) == EXPECTED_PHASE_RESTRICTIONS
    print(f"Per-phase seed exclusions: {tuple(seed_exclusions)}")
    print(f"Per-phase binary-phase restrictions: {tuple(phase_restrictions)}")
    print(f"Verified {sum(observed) + sum(seed_exclusions)} whole-phase exclusions.")


if __name__ == "__main__":
    main()
