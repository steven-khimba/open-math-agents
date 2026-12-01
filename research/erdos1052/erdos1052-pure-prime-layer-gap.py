"""Certify pure prime-index layer gaps without limiting the terminal count."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


next_vertices = run_path(str(Path(__file__).with_name('erdos1052-pure-forest-gap.py')))[
    'next_vertices'
]


def verify_gap(lower, upper, *, omit_three=False):
    # The other Mersenne primes have odd exponent. Enumerate terminal 3 here.
    stack = [(3, Fraction(1), ())]
    if not omit_three and Fraction(4, 3) < upper:
        stack.append((3, Fraction(4, 3), (3,)))

    count = 0
    greatest_horizon = 0
    while stack:
        last, abundance, roots = stack.pop()
        count += 1
        if abundance >= lower:
            raise AssertionError(f'Abundance in the proposed gap: {abundance}')
        cutoff = max(last, int(abundance / (upper - abundance)))
        deficit = 1 - abundance / lower
        horizon = int(Fraction(2 * len(roots) + 8) / deficit) + 1
        if horizon <= cutoff:
            continue
        greatest_horizon = max(greatest_horizon, horizon)
        for p, children in next_vertices(roots, cutoff, horizon):
            weight = abundance * Fraction(p + 1, p)
            if weight < upper:
                remaining = tuple(q for q in roots if q not in children)
                stack.append((p, weight, (*remaining, p)))
    return count, greatest_horizon


if __name__ == '__main__':
    for k in (1, 2, 4):
        target = 1 + Fraction(1, 1 << k)
        width = Fraction(1, 1 << 80)
        count, horizon = verify_gap(target - width, target + width)
        print(f'k={k}: excluded in {count} states, horizon {horizon:,}')
