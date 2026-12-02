"""Ordered residual enumeration for an odd transfer, defaulting to four rows."""

from fractions import Fraction
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from subprocess import run

REPO = Path(__file__).resolve().parent
HELPERS = run_path(str(REPO / 'erdos1052-small-binary-transfer.py'))
FACTOR = HELPERS['factor_counts']
BASE_OF = HELPERS['prime_power_base']
SMALL_DIVISORS = HELPERS['divisors_through_sqrt']
TWOS = HELPERS['twos']


def residuals(transfer, *, tighten=False, width=4, forbidden=frozenset()):
    solutions = []
    state_count = 0
    expected_cost = transfer.bit_length()
    supplied = FACTOR(transfer)

    def avoids_binary_group(value, base):
        return base not in forbidden and all((value + 1) % p for p in forbidden)

    def visit(target, left, cost_left, picked, occupied, missing, denominator_support):
        nonlocal state_count
        state_count += 1
        if cost_left < left or target <= 1 or forbidden & denominator_support:
            return
        lower = picked[-1] if picked else 1
        must_include = missing | denominator_support
        if occupied & denominator_support or len(must_include) > left:
            return
        if left == 2:
            n, m = target.as_integer_ratio()
            delta = n - m
            product = n * m
            bases = {2} | occupied | denominator_support
            for divisor in SMALL_DIVISORS(product, bases):
                x, x_rem = divmod(divisor + m, delta)
                y, y_rem = divmod(product // divisor + m, delta)
                if x_rem or y_rem or not lower < x < y or x % 2 == 0 or y % 2 == 0:
                    continue
                if gcd(x, y) != 1 or TWOS(x + 1) + TWOS(y + 1) != cost_left:
                    continue
                if any(x % p and y % p for p in must_include):
                    continue
                px, py = BASE_OF(x), BASE_OF(y)
                if px is None or py is None or {px, py} & occupied:
                    continue
                if not avoids_binary_group(x, px) or not avoids_binary_group(y, py):
                    continue
                if px in supplied and x < px**max(2, supplied[px]):
                    continue
                if py in supplied and y < py**max(2, supplied[py]):
                    continue
                solutions.append((*picked, x, y))
            return
        maximum = int(left * target / (target - 1))
        optional = left - len(must_include)
        if tighten:
            powers = (p**max(2, supplied[p]) if p in supplied else p for p in must_include)
            mandatory_ceiling = prod(Fraction(value + 1, value) for value in powers)
            if target > mandatory_ceiling:
                if optional == 0:
                    return
                maximum = min(maximum, int(optional * target / (target - mandatory_ceiling)))
        if tighten and optional == 0:
            values = []
            for p in must_include:
                value = p**max(2, supplied[p]) if p in supplied else p
                while value <= maximum:
                    if value > lower:
                        values.append(value)
                    value *= p
        else:
            values = range(lower + 2, maximum + 1, 2)
        for value in values:
            cost = TWOS(value + 1)
            if cost > cost_left - left + 1:
                continue
            base = BASE_OF(value)
            if base is None or base in occupied or (len(must_include) == left and base not in must_include):
                continue
            if not avoids_binary_group(value, base):
                continue
            if base in supplied and value < base**max(2, supplied[base]):
                continue
            remaining = target * Fraction(value, value + 1)
            candidates = denominator_support | FACTOR(value + 1).keys()
            remaining_support = {p for p in candidates if remaining.denominator % p == 0}
            visit(remaining, left - 1, cost_left - cost, (*picked, value),
                  occupied | {base}, missing - {base}, remaining_support)

    supplied_bases = set(supplied)
    visit(Fraction(1 << expected_cost, transfer), width, expected_cost, (), set(),
          supplied_bases, supplied_bases)
    return sorted(set(solutions)), state_count


EXPECTED = (
    (13, [(9, 17, 25, 169)]),
    (15, [(41, 49, 81, 125)]),
    (27, [(13, 25, 27, 49)]),
    (45, [(7, 9, 13, 25)]),
    (125, [(79, 157, 313, 625)]),
    (243, [(23, 137, 547, 2187)]),
    (343, [(3, 11, 43, 343)]),
    (441, [(11, 27, 43, 343)]),
)


def verify_binary_65341():
    script = REPO / 'erdos1052-pratt-transfer65341.gp'
    result = run(['gp', '-q', '-f', str(script)], input='', text=True, capture_output=True)
    assert result.returncode == 0 and not result.stderr.strip(), result.stderr
    assert 'Transfer 65341: all exponents through 80 excluded.' in result.stdout, result.stdout
    print(result.stdout.strip())

    search = run_path(str(REPO / 'erdos1052-low-transfer-exact.py'))['search_phase']
    transfer = 65_341
    product = 3 * transfer
    exponent = transfer.bit_length() + 1
    omitted = {3, 19, 181, 8191, 16381}
    for phase, budget, expected in ((1, transfer, 13), (0, product, 918_332)):
        status, states = search(product, exponent, budget, omitted, phase, 81, state_limit=1_000_000)
        assert (status, states) == ('GAP', expected), (phase, status, states)
        label = 'odd' if phase == 1 else 'even'
        print(f'Transfer 65341: {label} exponent search exhausted {states:,} states.')


def composite_band(first, last):
    hits = []
    states = primes = 0
    for transfer in range(first, last + 1, 2):
        if FACTOR(transfer) == {transfer: 1}:
            primes += 1  # The prime-transfer theorem covers these bands.
            continue
        rows, count = residuals(transfer, tighten=True)
        states += count
        if rows:
            hits.append((transfer, rows))
    return hits, states, primes


def main():
    if not __debug__:
        raise RuntimeError('Run without Python optimisation')
    hits = []
    states = 0
    for transfer in range(3, 4096, 2):
        rows, count = residuals(transfer)
        states += count
        if rows:
            hits.append((transfer, rows))
    assert tuple(hits) == EXPECTED, hits
    assert states == 544_420, states
    print(f'{len(hits)} four-row ledgers at D<=4095 in {states:,} states')

    extension, extension_states, _ = composite_band(4097, 32769)
    assert extension == [(7203, [(11, 27, 191, 16807)])], extension
    assert extension_states == 1_621_894, extension_states
    print(f'Only D=7203 adds a ledger through 32769 among composite transfers ({extension_states:,} states)')

    third_band, third_states, third_primes = composite_band(32771, 65537)
    assert third_band == [(65341, [(361, 8191, 16381, 32761)])], third_band
    assert third_states == 812_929 and third_primes == 3_031
    print(f'Only D=65341 adds a ledger through 65537 among composite transfers ({third_states:,} states)')

    fourth_band, fourth_states, fourth_primes = composite_band(65539, 131073)
    assert not fourth_band, fourth_band
    assert fourth_states == 1_728_915 and fourth_primes == 5_708
    print(f'No additional ledgers through 131073 among composite transfers ({fourth_states:,} states)')

    fifth_band, fifth_states, fifth_primes = composite_band(131075, 262145)
    assert not fifth_band, fifth_band
    assert fifth_states == 3_345_112 and fifth_primes == 10_749
    print(f'No additional ledgers through 262145 among composite transfers ({fifth_states:,} states)')

    final_band, final_states, final_primes = composite_band(262147, 524289)
    assert not final_band, final_band
    assert final_states == 6_164_146 and final_primes == 20_390
    print(f'No additional ledgers through 524289 among composite transfers ({final_states:,} states)')

    residual = (79, 157, 313, 625)
    simple = HELPERS['binary_group'](18, 125, {5, 79, 157, 313})
    assert simple == {3, 7, 11, 13, 19, 37, 109}
    odd_rows = (*residual, *simple)
    n = 2**18 * prod(odd_rows)
    assert n == 146361946186458562560000
    assert (2**18 + 1) * prod(row + 1 for row in odd_rows) == 2 * n
    print('Wall ledger and complete seed verified')
    verify_binary_65341()


if __name__ == '__main__':
    main()
