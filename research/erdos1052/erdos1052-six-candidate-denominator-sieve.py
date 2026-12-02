"""Check reduced determinant denominators by exact cost and abundance comparisons."""

from fractions import Fraction
from itertools import product
from math import gcd, prod
from pathlib import Path
from runpy import run_path


PRIMES = (15391, 15619, 16651, 17029, 17839, 18121)
GROUPS = ((3, 5, 19, 607, 19423), (7, 223), (31,))
ROOT_BOUND = Fraction(1000001, 1000000)
ORDINARY_BOUND = Fraction(2225, 2224)
EXPECTED = (
    (1, 1, 2, 2, 2, 2),
    (1, 1, 3, 3, 3, 3),
    (12, 15, 13, 10, 6, 6),
    (12, 15, 31, 16, 8, 13),
)


def prime_group(group):
    abundance = prod(Fraction(p + 1, p) for p in group)
    cost = sum(((p + 1) & -(p + 1)).bit_length() - 1 for p in group)
    return abundance, cost


def permits(p, h, cap, cost):
    prime_power = p**h
    m = prime_power.bit_length()
    while gcd(m, h) != 1:
        m += 1
    return (1 << (m * cost)) * cap.denominator**m <= prime_power**cost * cap.numerator**m


def verify():
    groups = [prime_group(group) for group in GROUPS]
    assert [cost for _, cost in groups] == [15, 8, 5]
    assert ROOT_BOUND > 1 + Fraction(1, 2**800)
    caps = [(a * ROOT_BOUND, c + root_cost) for (a, c), root_cost in zip(groups, (1, 1, 7), strict=True)]
    caps.append((ORDINARY_BOUND, 1))
    for index, (cap, cost) in enumerate(caps):
        # Blocks after the first available group can be left unpaired.
        others = [*groups[index+1:], (ORDINARY_BOUND, 1), (ROOT_BOUND, 1)]
        assert all(value**cost <= cap**block_cost for value, block_cost in others)
        assert all(previous**cost >= cap**previous_cost for previous, previous_cost in caps[:index])
        minima = []
        for p, expected in zip(PRIMES, EXPECTED[index], strict=True):
            assert all(not permits(p, h, cap, cost) for h in range(1, expected))
            assert permits(p, expected, cap, cost)
            minima.append(expected)
        print('Absent group prefix', index, 'minimum possible denominators', tuple(minima))
    assert not any(permits(p, 2, *caps[1]) for p in PRIMES)


def owner_profiles(h):
    # 0 is the binary forest. The three repeated forests are 1=r, 2=z, 3=w.
    groups = [prime_group(group) for group in GROUPS]
    feasible = set()
    for mask in range(4):
        downstream = {3} | {origin for origin in (1, 2) if mask & (1 << (origin - 1))}
        if downstream == {3}:
            continue  # The exact singleton check below covers this case.
        for owner3, owner7 in product(range(4), repeat=2):
            caps = [(ORDINARY_BOUND, 1)]
            for origin in downstream:
                value, cost = ROOT_BOUND, (7 if origin == 1 else 1)
                for owner, (block, units) in zip((owner3, owner7, 1), groups, strict=True):
                    if owner == origin:
                        value *= block
                        cost += units
                if origin in (owner3, owner7):
                    # At least one additional simple parent is needed, even if both tops share it.
                    value *= ORDINARY_BOUND
                    cost += 1
                caps.append((value, cost))
            if any(permits(16651, h, cap, cost) for cap, cost in caps):
                feasible.add((mask, owner3, owner7))
    return feasible


def verify_owners():
    roots = (3967, 167772161, 16651)
    for top, expected in ((223, (222, 74, 222)), (19423, (9711, 9711, 6474))):
        orders = tuple(next(k for k in range(1, top) if pow(p, k, top) == 1) for p in roots)
        assert orders == expected
        # All named rows have successors coprime to this group's top.
        assert all((p + 1) % top for group in GROUPS for p in group)
    expected_counts = [(0, 0), (20, 0), (28, 0)] + [(36, 8)] * 2 + [(39, 11)] * 7 + [(44, 16)] * 4
    for h, expected in enumerate(expected_counts, 1):
        profiles = owner_profiles(h)
        restricted = {(mask, a, b) for mask, a, b in profiles
                      if a == 0 or (a in (1, 2) and not (mask & (1 << (a - 1))))}
        assert (len(profiles), len(restricted)) == expected
        if h == 2:
            assert all(owner3 in (2, 3) for _, owner3, _ in profiles)
        print('h', h, 'surviving owner assignments', len(profiles), 'with 3 absent downstream', len(restricted))


def verify_singleton():
    w = 16651
    capping = run_path(str(Path(__file__).with_name('erdos1052-six-candidate-capping-paths.py')))
    binary = capping['BINARY']
    cap = 1 / (1 - binary['terminal_tail'](w))
    intervals = capping['tightened_intervals'](w, cap, error=Fraction(1, 2**800))
    assert binary['small_groups'](w)[2][0] == 7933
    admitted = []
    for h in range(1, 254):
        power = w**h
        m = power.bit_length()
        if gcd(m, h) != 1:
            continue
        numerator, denominator = 1 << m, power
        top, bottom, k = numerator, denominator, 1
        while top < 2 * bottom:
            for mask, (lo, hi, _) in enumerate(intervals):
                if mask & 4:
                    continue
                if lo.numerator * bottom <= top * lo.denominator and top * hi.denominator <= hi.numerator * bottom:
                    admitted.append((h, m, k, mask))
            top *= numerator
            bottom *= denominator
            k += 1
    assert admitted == [(253, 3548, 2, 10)], admitted
    print('Singleton matches through denominator 253:', admitted)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run the verifier with Python assertions enabled.')
    verify()
    verify_owners()
    verify_singleton()
