"""Upper bounds for sorted high nonroot dyadic costs using distinct prime rows."""

import argparse
from fractions import Fraction
from functools import cache

from sympy.ntheory.primetest import mr

from h2_3e19_phase2_small_children import CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE, prefix_states


@cache
def high_cost_rows(power, odd_part):
    # For h > power - 12, the odd part is < 4096. Its only possible
    # factors are free small endpoints and unused copies of 3.
    result = []
    for h in range(power - 11, power + 1):
        p = (odd_part << h) - 1
        if p >= 1 << power:
            break
        if p > CUTOFF and mr(p, [2, 3, 5, 7, 11, 13, 17]):
            result.append((h, p))
    return result


def pack(state, powers):
    endpoints, charge, abundance = state
    products = [3**j for j in range(charge + 1) if 3**j < 4096]
    for q in sorted(endpoints):
        products += [q * d for d in products if q * d < 4096]
    selected = set()
    total = 0
    for t in powers:
        # Distinct rows with nested size constraints admit a greedy
        # exchange. Any row displaced from this slot fits a later one.
        # An unlisted row costs at most t-12 and may be treated as free.
        h, p = max((row for d in products for row in high_cost_rows(t, d)
                    if row[1] not in selected), default=(t - 12, None))
        selected.add(p)
        total += h
        yield total


def index_bound(state, slots, paid, known):
    _, charge, abundance = state
    k = (abundance.numerator & -abundance.numerator).bit_length() - 1
    base = 17 * abundance.denominator * 3**(charge + slots)
    for j in range(known, slots):
        paid = 2 * paid + (base * 3**j).bit_length() - j
    return (k + paid + 23 + slots) // 4


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--powers", nargs="+", type=int,
                        default=[26, 38, 52, 62, 64, 64, 64, 80, 80],
                        help="assumed ordered upper bounds on the bit lengths of high nonroots")
    powers = parser.parse_args().powers
    if powers != sorted(powers) or powers[0] < 13:
        parser.error("require nondecreasing bit lengths of at least 13")
    lower = PHASE_TWO_ABUNDANCE / (1 + Fraction(1, 1 << (4 * MIN_INDEX)))
    states = list(prefix_states(CUTOFF, 12, lower, PHASE_TWO_ABUNDANCE, terminal_is_seed=True))
    assert len(states) == 11632
    sums = [list(pack(state, powers))[-1] for state in states]
    print(powers, 'maximum sum', max(sums))
    for slots in (11, 12, 13, 14, 15, 20):
        if slots >= len(powers):
            print(slots, max(index_bound(state, slots, paid, len(powers))
                             for state, paid in zip(states, sums)))


if __name__ == "__main__":
    main()
