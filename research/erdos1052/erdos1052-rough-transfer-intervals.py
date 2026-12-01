"""Check the exact interval measure and density constant for rough transfers."""

from argparse import ArgumentParser
from bisect import bisect_left
from fractions import Fraction
from math import isqrt
from pathlib import Path
from runpy import run_path


ROUGHNESS = 1_000_000
INFLATION = Fraction(10_000, 9_999)
FERMAT_ROOT_LOSS = Fraction(258, 257)
ROUGHNESS_CHOICES = (108, 128, 160, 192, 256, 320, 512, 768, 1024, 1500, 2048,
                     3072, 4096, 6144, 8192, 10_000, 15_000, 20_000)
SHELL_STEPS = (2, 3, 5, 8, 10, 15, 20, 30, 40, 50, 60, 80, 100, 150, 200,
               300, 400, 500, 700, 1000, 1500, 2000)
ROUNDING_SCALE = 10**18


def primes_below(cutoff):
    is_prime = bytearray(b'\x01') * cutoff
    is_prime[:2] = b'\x00\x00'
    for p in range(2, isqrt(cutoff - 1) + 1):
        if is_prime[p]:
            is_prime[p * p:cutoff:p] = bytes((cutoff - 1 - p * p) // p + 1)
    return [p for p in range(3, cutoff, 2) if is_prime[p]]


def avoidance_density_lower(primes):
    lower = ROUNDING_SCALE
    for p in primes:
        lower = lower * (p - 1) // p
    return Fraction(lower, ROUNDING_SCALE)


def fermat_divisors(primes):
    return [p for p in primes if pow(2, (p - 1) & -(p - 1), p) == 1]


def exclusion_intervals(helpers, inflation=INFLATION):
    union, intersection = helpers['union'], helpers['intersection']

    def scaled(gaps, scale, inflation):
        below_base = [(Fraction(1), scale)]
        transfers = [(scale * inflation * Fraction(a, 1000), scale * Fraction(b, 1000))
                     for a, b in gaps]
        return union(below_base + transfers)

    all_shapes = scaled(helpers['PURE_GAPS'], Fraction(1), inflation)
    simple_three = scaled(helpers['NO_THREE_GAPS'], Fraction(4, 3), inflation * FERMAT_ROOT_LOSS)
    fixed_chain = scaled(helpers['NO_THREE_GAPS'], Fraction(8, 5), inflation)
    return union(all_shapes + intersection(simple_three, fixed_chain))


def refined_density_lower(helpers, primes, one_three_gaps):
    fermat = fermat_divisors(primes)
    tail = Fraction(31, 10 * isqrt(ROUGHNESS))
    bad_small = [p for p in fermat if p == 3 or p % 3 == 2]
    mandatory_three = avoidance_density_lower(bad_small) * (1 - tail) / 3

    charge_suffix = [0]
    for p in reversed(primes):
        square = (p - 1)**2
        charge_suffix.append(charge_suffix[-1] + (ROUNDING_SCALE + square - 1) // square)
    rough_choices = []
    for cutoff in ROUGHNESS_CHOICES:
        count = bisect_left(primes, cutoff)
        rough_density = avoidance_density_lower(primes[:count])
        fermat_risk = tail + sum(Fraction(1, p) for p in fermat if p >= cutoff)
        scaled = charge_suffix[len(primes) - count]
        mean_charge = Fraction(scaled, ROUNDING_SCALE) + Fraction(1, ROUGHNESS - 2)
        rough_choices.append((rough_density, fermat_risk, mean_charge))

    tolerances = [Fraction(step, 10_000) for step in SHELL_STEPS]

    def shell_bound(lengths, *, avoid_fermat=True):
        total = Fraction(0)
        for tolerance, longer, shorter in zip(tolerances, lengths, lengths[1:] + [Fraction(0)]):
            assert longer >= shorter
            log_lower = tolerance / (1 + tolerance)
            best = max(density * max(0, 1 - (risk if avoid_fermat else 0) - mean_charge / log_lower)
                       for density, risk, mean_charge in rough_choices)
            total += (longer - shorter) * best
        return total

    lengths = []
    for tolerance in tolerances:
        intervals = exclusion_intervals(helpers, 1 + tolerance)
        lengths.append(sum((b - max(a, Fraction(4, 3)) for a, b in intervals
                            if b > Fraction(4, 3)), Fraction(0)))
    additional = shell_bound(lengths)

    def inflated_lengths(gaps, ceiling):
        result = []
        for tolerance in tolerances:
            intervals = helpers['union']([((1 + tolerance) * Fraction(a, 1000),
                                           min(Fraction(b, 1000), ceiling)) for a, b in gaps])
            result.append(sum((b - a for a, b in intervals), Fraction(0)))
        return result

    three = shell_bound(inflated_lengths(one_three_gaps, Fraction(2)), avoid_fermat=False) / 3
    fermat_primes = (5, 17, 257, 65_537)
    fermat_shell = (shell_bound(inflated_lengths(helpers['NO_THREE_GAPS'], Fraction(4, 3)))
                    * sum(Fraction(1, p) for p in fermat_primes))
    return mandatory_three, additional, three, fermat_shell, fermat


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--list', action='store_true', help='List exact open mantissa intervals')
    args = parser.parse_args()
    helpers = run_path(str(Path(__file__).with_name('erdos1052-prime-transfer-intervals.py')))
    verify_gap = run_path(str(Path(__file__).with_name('erdos1052-pure-prime-layer-gap.py')))[
        'verify_gap'
    ]
    for gaps, omit_three in ((helpers['PURE_GAPS'], False), (helpers['NO_THREE_GAPS'], True)):
        for a, b in gaps:
            verify_gap(Fraction(a, 1000), Fraction(b, 1000), omit_three=omit_three)
    intervals = exclusion_intervals(helpers)
    length = sum((b - a for a, b in intervals), Fraction(0))
    assert length == Fraction(877_753_939, 1_284_871_500)
    primes = primes_below(ROUGHNESS)
    rough_density = avoidance_density_lower(primes)
    assert rough_density > Fraction(81, 1000)
    conditional_good = 1 - Fraction(6, isqrt(ROUGHNESS)) - Fraction(10_000, ROUGHNESS - 2)
    excluded = length * rough_density * conditional_good
    assert excluded > Fraction(54, 1000)
    print(f'{len(intervals)} intervals with length {length} ({float(length):.2%})')
    print(f'Original single-threshold density bound: {float(excluded):.4%}')
    semiprime = run_path(str(Path(__file__).with_name('erdos1052-semiprime-three-intervals.py')))
    pure = run_path(str(Path(__file__).with_name('erdos1052-pure-forest-gap.py')))
    for a, b in semiprime['GAPS']:
        semiprime['verify_gap'](Fraction(a, 1000), Fraction(b, 1000),
                                pure['next_vertices'], pure['could_be_prime'])
    mandatory_three, additional, three, fermat_shell, fermat = refined_density_lower(
        helpers, primes, semiprime['GAPS'])
    assert len(fermat) == 10
    combined = mandatory_three + additional + three + fermat_shell
    assert combined > Fraction(262, 1000)
    print(f'Mandatory simple 3: {float(mandatory_three):.4%}')
    print(f'Additional disjoint intervals: {float(additional):.4%}')
    print(f'One 3 factor and rough cofactor: {float(three):.4%}')
    print(f'One Fermat-prime factor and rough cofactor: {float(fermat_shell):.4%}')
    print(f'Certified combined density: {float(combined):.4%}')
    if args.list:
        for lower, upper in intervals:
            print(f'({lower}, {upper})')


if __name__ == '__main__':
    main()
