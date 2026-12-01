"""Exclude six future components after (3, 5, 7, 13, 73, 961)."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73, 961)
COST_CLASSES = {1: (1, 12), 2: (19, 24), 3: (7, 48)}


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    fermat = run_path(str(directory / 'erdos1052-residual-65537-prefix.py'))
    suffix = run_path(str(directory / 'erdos1052-residual-65537-suffix-cap.py'))
    suffix['verify']()
    factor, twos = binary['factor_counts'], binary['twos']
    q, abundance = suffix['TRANSFER'], suffix['abundance']
    large = fermat['verify_phase_two_factor'](factor)

    def odd_successors(value):
        return Counter({p: e for p, e in factor(value + 1).items() if p != 2})

    used = {}
    seeds = Counter({q: 1})
    for value in PREFIX:
        [(p, exponent)] = factor(value).items()
        assert p not in used
        used[p] = exponent
        seeds.update(odd_successors(value))
    assert tuple(used) == (3, 5, 7, 13, 73, 31) and used[31] == 2
    assert seeds == {q: 1, 3: 1, 7: 1, 13: 1, 37: 2}
    assert 17 - sum(twos(w + 1) for w in PREFIX) == 8
    target = Fraction(1 << 17, q) / prod(map(abundance, PREFIX))
    low = ceil(1 / (target - 1))
    assert low == 1186
    assert q % 3 == 2 and q % 4 == 37 % 4 == 1
    assert 37**6 % 13 == 12

    # Six components would leave four optional slots of total
    # cost six. At low transfer phase its two recipients are
    # known. The next two phases each force five fresh bases.
    known = {*used, q, 37}
    assert factor(q**2 + 1) == {2: 1, 5: 1, 8681: 1, 49477: 1}
    assert q**4 + 1 == 2 * 17 * large
    for exponent, factors in (
        (8, (257, 311537, 70569649, 73870129, 407692659264049)),
        (16, (4365089, 58689313, 38899171806337, 731762088686190817,
              7941317009635833532183463618657)),
    ):
        assert 2 * prod(factors) == q**exponent + 1
        for index, value in enumerate(factors):
            assert value > 1 and gcd(value, prod(known)) == 1
            assert gcd(value, prod(factors[:index])) == 1

    # At high phase every recipient is 1 mod 64. No known base
    # qualifies. Only three of the four optional slots can receive,
    # because their total cost is six and a recipient costs one.
    assert all(p % 64 != 1 for p in known - {q})
    assert (q**32 + 1) // 2 > q**30

    def power_bands(p, minimum, saturated):
        exponent = minimum
        while (value := p**exponent) < 10**14:
            cost = twos(value + 1)
            if value >= low and value % 3 == 1 and cost <= 3 and all((value + 1) % r for r in saturated):
                mass = abundance(value)
                yield mass, mass, cost
            exponent += 1
        for cost in {1, twos(p + 1)}:
            if cost <= 3:
                yield Fraction(1), abundance(p**exponent), cost

    def bands_can_fit(lower, upper, start, costs, saturated):
        if not costs:
            return lower <= 1 <= upper
        if upper <= 1:
            return False
        if lower <= 1:
            return True  # No finite upper bound.
        residue, modulus = COST_CLASSES[costs[0]]
        start = max(start, ceil(1 / (upper - 1)))
        # Every later atom is at least the first, so the reciprocal
        # deficit of their abundance is at most count/(first+1).
        stop = floor(len(costs) * lower / (lower - 1))
        for value in range(start + (residue - start) % modulus, stop + 1, modulus):
            if all((value + 1) % p for p in saturated):
                mass = abundance(value)
                if bands_can_fit(lower / mass, upper / mass, value + 1, costs[1:], saturated):
                    return True
        return False

    powers_37 = []
    for exponent in (2, 3, 4, 5, 7, 8):
        value = 37**exponent
        mass = abundance(value)
        powers_37.append((mass, mass, odd_successors(value)))
    # Larger exponents are split by dyadic part 1, 2, 4, 8 or ≥16.
    # In each of the first four groups the successor inherits all
    # factors of the minimal successor for that dyadic part.
    for initial, minimum in ((1, 9), (2, 10), (4, 12), (8, 24), (16, 16)):
        assert minimum >= 9 and all((e & -e) != initial for e in range(9, minimum))
        inherited = odd_successors(37**initial) if initial <= 8 else Counter()
        powers_37.append((Fraction(1), abundance(37**minimum), inherited))

    bands = 0
    for lower_37, upper_37, supplies_37 in powers_37:
        for exponent, supplies_q in (
            (2, {5: 1, 8681: 1, 49477: 1}),
            (4, {17: 1, large: 1}),
            (32, {}),
        ):
            received = seeds + supplies_37 + Counter(supplies_q)
            if any(received.get(p, 0) > power for p, power in used.items()):
                continue
            mandatory = received.keys() - known
            huge = int(exponent == 32)
            assert not huge or all(p % 64 != 1 for p in mandatory)
            free = 4 - len(mandatory) - huge
            if free < 0:
                continue
            saturated = {p for p, power in used.items() if received.get(p, 0) == power}
            for fixed_bands in product(*(power_bands(p, received[p], saturated) for p in sorted(mandatory))):
                cost = 6 - sum(row[2] for row in fixed_bands) - huge
                if not free <= cost <= 3 * free:
                    continue
                lower = target / (upper_37 * abundance(q**exponent) * prod(row[1] for row in fixed_bands))
                if huge:
                    lower /= abundance(q**10)
                upper = target / (lower_37 * prod(row[0] for row in fixed_bands))
                for pattern in product((1, 2, 3), repeat=free):
                    if sum(pattern) == cost:
                        bands += 1
                        assert not bands_can_fit(lower, upper, low, pattern, saturated)
    print(f'{PREFIX}: exactly eight components remain, all with cost one ({bands:,} abundance ranges).')


if __name__ == '__main__':
    verify()
