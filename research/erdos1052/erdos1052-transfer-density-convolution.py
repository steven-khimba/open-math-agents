"""Certify disjoint transfer density bounds by rounded CRT convolution."""

from fractions import Fraction
from math import factorial
from pathlib import Path
from runpy import run_path


PRIME_CUTOFF = 20_000
TAIL_CUTOFF = 1_000_000
LOG_SCALE = 10_000
PROBABILITY_SCALE = 10**18
LENGTH_SCALE = 10**8
MAX_BIN = 2_000
MARGINS = range(2, 81)


def ceiling(value):
    return -(-value.numerator // value.denominator)


def weight(p):
    z = Fraction(1, p - 1)
    upper_log = sum((-1)**(j + 1) * z**j / j for j in range(1, 6))
    return ceiling(LOG_SCALE * upper_log)


def inflation(index):
    z = Fraction(index, LOG_SCALE)
    partial = sum(z**j / factorial(j) for j in range(13))
    tail = z**13 / factorial(13) / (1 - z / 14)
    return Fraction(ceiling(LENGTH_SCALE * (partial + tail)), LENGTH_SCALE)


def distribution(primes, absent, *, conditional_three_free=False):
    masses = [PROBABILITY_SCALE] + [0] * MAX_BIN
    for p in primes:
        if p >= PRIME_CUTOFF:
            break
        if p == 3 and conditional_three_free:
            continue
        step = weight(p)
        next_masses = [0] * (MAX_BIN + 1)
        for i, count in enumerate(masses):
            previous = next_masses[i - step] if i >= step and p not in absent else 0
            next_masses[i] = ((p - 1) * count + previous) // p
        masses = next_masses
    return masses


def density(masses, lengths, mean, extra_risk):
    margins = [(m, max(0, PROBABILITY_SCALE - ceiling(
        PROBABILITY_SCALE * (extra_risk + mean * LOG_SCALE / m)))) for m in MARGINS]
    numerator = sum(count * max(probability * lengths[i + m] for m, probability in margins)
                    for i, count in enumerate(masses) if count)
    return Fraction(numerator, PROBABILITY_SCALE**2 * LENGTH_SCALE)


def interval_measure(gaps, factor, upper):
    return sum(max(Fraction(0), min(Fraction(b, 1000), upper) - factor * Fraction(a, 1000))
               for a, b in gaps)


def main():
    repo = Path(__file__).parent
    rough = run_path(str(repo / 'erdos1052-rough-transfer-intervals.py'))
    intervals = run_path(str(repo / 'erdos1052-prime-transfer-intervals.py'))
    ternary = run_path(str(repo / 'erdos1052-semiprime-three-intervals.py'))
    pure_gap = run_path(str(repo / 'erdos1052-pure-prime-layer-gap.py'))['verify_gap']
    pure = run_path(str(repo / 'erdos1052-pure-forest-gap.py'))
    for gaps, omit_three in ((intervals['PURE_GAPS'], False), (intervals['NO_THREE_GAPS'], True)):
        for a, b in gaps:
            pure_gap(Fraction(a, 1000), Fraction(b, 1000), omit_three=omit_three)
    for budget, gaps in ((1, ternary['GAPS']), (2, ternary['TWO_THREE_GAPS'])):
        for a, b in gaps:
            ternary['verify_gap'](Fraction(a, 1000), Fraction(b, 1000),
                                  pure['next_vertices'], pure['could_be_prime'], budget=budget)

    primes = rough['primes_below'](TAIL_CUTOFF)
    fermat = rough['fermat_divisors'](primes)
    forbidden = frozenset(p for p in fermat if p == 3 or p % 3 == 2)
    tail_fermat = Fraction(31, 10_000)
    extra_risk = tail_fermat + sum(Fraction(p)**-1 for p in forbidden if p >= PRIME_CUTOFF)
    mandatory_three = rough['avoidance_density_lower'](forbidden) * (1 - tail_fermat) / 3
    mean = Fraction(sum(ceiling(Fraction(PROBABILITY_SCALE, (p - 1)**2))
                        for p in primes if p >= PRIME_CUTOFF), PROBABILITY_SCALE)
    mean += Fraction(1, TAIL_CUTOFF - 2)

    factors = [inflation(i) for i in range(MAX_BIN + MARGINS.stop)]
    upper_lengths = []
    for factor in factors:
        gaps = rough['exclusion_intervals'](intervals, factor)
        length = sum(b - max(a, Fraction(4, 3)) for a, b in gaps if b > Fraction(4, 3))
        upper_lengths.append(int(LENGTH_SCALE * length))
    upper_three = density(distribution(primes, forbidden), upper_lengths, mean, extra_risk)

    captured_lengths = [int(LENGTH_SCALE * interval_measure(intervals['NO_THREE_GAPS'], factor,
                                                            Fraction(4, 3))) for factor in factors]
    captured = sum(density(distribution(primes, forbidden - {p}), captured_lengths, mean, extra_risk) / p
                   for p in (5, 17, 257, 65_537))
    conditional_three_free = distribution(primes, frozenset(), conditional_three_free=True)
    ternary_values = []
    for budget, gaps in ((1, ternary['GAPS']), (2, ternary['TWO_THREE_GAPS'])):
        lengths = [int(LENGTH_SCALE * interval_measure(gaps, factor, Fraction(2)))
                   for factor in factors]
        ternary_values.append(Fraction(2, 3**(budget + 1)) * density(
            conditional_three_free, lengths, mean, Fraction(0)))

    combined = mandatory_three + upper_three + captured + sum(ternary_values)
    print(f'Mandatory simple 3 below 4/3: {float(mandatory_three):.4%}')
    print(f'Remaining intervals with simple 3: {float(upper_three):.4%}')
    print(f'Direct Fermat-prime factors: {float(captured):.4%}')
    for budget, value in enumerate(ternary_values, start=1):
        print(f'Exactly {budget} factors of 3: {float(value):.4%}')
    print(f'Certified combined density: {float(combined):.4%}')
    assert combined > Fraction(2929, 10_000)


if __name__ == '__main__':
    main()
