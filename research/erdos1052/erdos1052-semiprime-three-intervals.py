"""Certify gaps after deleting the q-return path from a transfer 3q."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
from math import prod
from pathlib import Path
from runpy import run_path


# Half-open residual abundance gaps, with endpoints in thousandths.
GAPS = (
    (1001, 1002), (1006, 1007), (1012, 1013), (1014, 1021), (1024, 1029),
    (1048, 1049), (1066, 1071), (1074, 1075), (1076, 1077), (1092, 1094),
    (1102, 1103), (1111, 1116), (1117, 1125), (1128, 1134), (1137, 1142),
    (1164, 1165), (1394, 1395), (1682, 1683), (1719, 1720), (1721, 1728),
    (1735, 2000),
)
TWO_THREE_GAPS = ((1006, 1007), (1018, 1021), (1922, 1929), (1937, 2000))
MINIMUM_Q = 10_000
SMALL_RETURN_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61)


def next_with_charge(roots, charge, cutoff, horizon, pure_vertices, could_be_prime, base):
    for p, children in pure_vertices(roots, cutoff, horizon):
        if p != base:
            yield p, children, charge
    for spent in range(1, charge + 1):
        for count in range(len(roots) + 1):
            for children in combinations(roots, count):
                odd_part = base**spent * prod(children)
                twos = max(1, ((cutoff + 1) // odd_part).bit_length())
                successor = odd_part << twos
                while successor <= horizon + 1:
                    if could_be_prime(successor - 1):
                        yield successor - 1, children, charge - spent
                    successor *= 2


def verify_gap(lower, upper, pure_vertices, could_be_prime, *, base=3, budget=1, omit_three=False,
               required_prime=None):
    # The pure generator uses odd Mersenne exponents, so handle simple 3 here.
    if required_prime is not None:
        assert base == 3 and budget >= 1 and required_prime in (5, 7)
        # With repeated base 3, the only possible simple row before 7 is 5.
        if required_prime == 5:
            prefixes = [(5, Fraction(6, 5), (5,), budget - 1)]
        else:
            prefixes = [(7, Fraction(8, 7), (7,), budget),
                        (7, Fraction(48, 35), (5, 7), budget - 1)]
        stack = [prefix for prefix in prefixes if prefix[1] < upper]
    else:
        stack = [(3, Fraction(1), (), budget)]
        if not omit_three and base != 3 and Fraction(4, 3) < upper:
            stack.append((3, Fraction(4, 3), (3,), budget))
    states = greatest_horizon = 0
    while stack:
        last, abundance, roots, charge = stack.pop()
        states += 1
        if abundance >= lower:
            raise AssertionError(f'Abundance in the proposed gap: {abundance}')
        cutoff = max(last, int(abundance / (upper - abundance)))
        coefficient = 2 * len(roots) + 8 + 2 * charge
        horizon = int(Fraction(coefficient) / (1 - abundance / lower)) + 1
        if horizon <= cutoff:
            continue
        greatest_horizon = max(greatest_horizon, horizon)
        candidates = next_with_charge(roots, charge, cutoff, horizon, pure_vertices, could_be_prime, base)
        for p, children, remaining_charge in candidates:
            weight = abundance * Fraction(p + 1, p)
            if weight < upper:
                remaining = tuple(q for q in roots if q not in children)
                stack.append((p, weight, (*remaining, p), remaining_charge))
    return states, greatest_horizon


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--list', action='store_true', help='List exact open mantissa intervals')
    parser.add_argument('--small-prime-gaps', action='store_true',
                        help='Check one-return gaps for odd primes through 61')
    args = parser.parse_args()
    helpers = run_path(str(Path(__file__).with_name('erdos1052-pure-forest-gap.py')))
    if args.small_prime_gaps:
        total = 0
        for base in SMALL_RETURN_PRIMES:
            bits = {13: 80, 53: 50, 61: 50}.get(base, 40)
            center = Fraction(base, 1 << (base.bit_length() - 1))
            width = Fraction(1, 1 << bits)
            count, horizon = verify_gap(center - width, center + width,
                                        helpers['next_vertices'], helpers['could_be_prime'], base=base)
            total += count
            print(f'p={base}: gap radius 2^-{bits}, {count:,} states, horizon {horizon:,}')
        print(f'Certified {len(SMALL_RETURN_PRIMES)} one-return gaps in {total:,} states')
        return
    total = max_horizon = 0
    intervals = []
    inflation = Fraction(MINIMUM_Q, MINIMUM_Q - 1)
    for a, b in GAPS:
        lower, upper = Fraction(a, 1000), Fraction(b, 1000)
        count, horizon = verify_gap(lower, upper, helpers['next_vertices'], helpers['could_be_prime'])
        total += count
        max_horizon = max(max_horizon, horizon)
        if inflation * lower < upper:
            intervals.append((inflation * lower, upper))
    length = sum((b - a for a, b in intervals), Fraction(0))
    assert length == Fraction(3_234_251, 9_999_000)
    print(f'{len(intervals)} intervals, {total:,} states, horizon {max_horizon:,}')
    print(f'Semiprime transfer 3q exclusion length: {length} ({float(length):.2%})')
    center, radius = Fraction(3, 2), Fraction(1, 1 << 40)
    count, horizon = verify_gap(center - radius, center + radius,
                                helpers['next_vertices'], helpers['could_be_prime'])
    print(f'One-return gap at 3/2: {count} states, horizon {horizon:,}')

    spectra = run_path(str(Path(__file__).with_name('erdos1052-prime-transfer-intervals.py')))
    pure_gap = run_path(str(Path(__file__).with_name('erdos1052-pure-prime-layer-gap.py')))[
        'verify_gap'
    ]
    for a, b in spectra['NO_THREE_GAPS']:
        pure_gap(Fraction(a, 1000), Fraction(b, 1000), omit_three=True)

    def scaled(scale):
        return spectra['union']([(Fraction(1), scale)] +
                                [(scale * inflation * Fraction(a, 1000),
                                  scale * Fraction(b, 1000))
                                 for a, b in spectra['NO_THREE_GAPS']])

    shaped = spectra['union'](intervals + spectra['intersection'](scaled(1), scaled(Fraction(6, 5))))
    shaped_length = sum((b - a for a, b in shaped), Fraction(0))
    assert shaped_length == Fraction(1_679_054, 2_083_125)
    print(f'Exclusion length with the exponent-shape condition: {shaped_length} ({float(shaped_length):.2%})')
    if args.list:
        for name, ranges in (('One-3-return gaps', intervals), ('With the exponent-shape condition', shaped)):
            print(name)
            for lower, upper in ranges:
                print(f'({lower}, {upper})')


if __name__ == '__main__':
    main()
