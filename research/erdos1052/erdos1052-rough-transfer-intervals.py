"""Check the exact interval measure and density constant for rough transfers."""

from argparse import ArgumentParser
from fractions import Fraction
from math import isqrt
from pathlib import Path
from runpy import run_path


ROUGHNESS = 1_000_000
INFLATION = Fraction(10_000, 9_999)
FERMAT_ROOT_LOSS = Fraction(258, 257)


def relative_rough_density_lower(cutoff):
    is_prime = bytearray(b'\x01') * cutoff
    is_prime[:2] = b'\x00\x00'
    for p in range(2, isqrt(cutoff - 1) + 1):
        if is_prime[p]:
            is_prime[p * p:cutoff:p] = bytes((cutoff - 1 - p * p) // p + 1)
    scale = 10**18
    lower = scale
    for p in range(3, cutoff, 2):
        if is_prime[p]:
            lower = lower * (p - 1) // p
    return Fraction(lower, scale)


def exclusion_intervals(helpers):
    union, intersection = helpers['union'], helpers['intersection']

    def scaled(gaps, scale, inflation):
        below_base = [(Fraction(1), scale)]
        transfers = [(scale * inflation * Fraction(a, 1000), scale * Fraction(b, 1000))
                     for a, b in gaps]
        return union(below_base + transfers)

    all_shapes = scaled(helpers['PURE_GAPS'], Fraction(1), INFLATION)
    simple_three = scaled(helpers['NO_THREE_GAPS'], Fraction(4, 3), INFLATION * FERMAT_ROOT_LOSS)
    fixed_chain = scaled(helpers['NO_THREE_GAPS'], Fraction(8, 5), INFLATION)
    return union(all_shapes + intersection(simple_three, fixed_chain))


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
    rough_density = relative_rough_density_lower(ROUGHNESS)
    assert rough_density > Fraction(81, 1000)
    conditional_good = 1 - Fraction(6, isqrt(ROUGHNESS)) - Fraction(10_000, ROUGHNESS - 2)
    excluded = length * rough_density * conditional_good
    assert excluded > Fraction(54, 1000)
    print(f'{len(intervals)} intervals with length {length} ({float(length):.2%})')
    print(f'Certified density lower bound among odd transfer values: {float(excluded):.4%}')
    if args.list:
        for lower, upper in intervals:
            print(f'({lower}, {upper})')


if __name__ == '__main__':
    main()
