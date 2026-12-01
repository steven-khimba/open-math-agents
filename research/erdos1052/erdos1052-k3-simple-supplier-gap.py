"""Check uncapped binary abundance gaps at the certified prime-power transfers."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
TAIL = run_path(str(HERE / 'erdos1052-uncapped-terminal-tail.py'))
COULD_BE_PRIME = run_path(str(HERE / 'erdos1052-pure-forest-gap.py'))['could_be_prime']
SMOOTH_NUMBERS = run_path(str(HERE / 'erdos1052-unbounded-return-forests.py'))['smooth_numbers']
BOUNDED_CHILDREN = TAIL['bounded_children']


def next_rows(roots, budget, repeated, excluded, cutoff, horizon):
    for child_product, children in BOUNDED_CHILDREN(roots, (horizon + 1) // 2):
        charge = 1
        while budget % charge == 0:
            odd_part = child_product * charge
            power = max(1, ((cutoff + 1) // odd_part).bit_length())
            successor = odd_part << power
            while successor <= horizon + 1:
                prime = successor - 1
                if prime not in excluded and COULD_BE_PRIME(prime):
                    yield prime, children, charge
                successor *= 2
            charge *= repeated


def verify(transfer, repeated, residual, precision, state_limit):
    target = Fraction(transfer, 1 << (transfer.bit_length() - 1))
    lower = target - Fraction(1, precision)
    excluded = {repeated, *residual}
    terminals = TAIL['make_next_rows']((repeated,), SMOOTH_NUMBERS, COULD_BE_PRIME, residual)
    terminal_deficit = TAIL['make_terminal_deficit']((repeated,), terminals)
    # The helper enumerates strictly above 3. Treat row 3, with successor 4,
    # independently as the first row or omit it altogether.
    assert 3 not in excluded and Fraction(4, 3) < lower
    stack = [(3, Fraction(1), (), transfer), (3, Fraction(4, 3), (3,), transfer)]
    states = greatest_horizon = greatest_roots = 0
    while stack:
        last, abundance, roots, budget = stack.pop()
        states += 1
        assert states <= state_limit, ('state limit', states)
        assert abundance < lower, ('abundance in the interval', abundance, roots, budget)
        cutoff = max(last, int(abundance / (target - abundance)))
        deficit = 1 - abundance / lower
        power = (cutoff + 1).bit_length()
        if Fraction(2 * len(roots), cutoff + 1) + terminal_deficit(power - 1) < deficit:
            continue
        while Fraction(2 * len(roots), 1 << power) + terminal_deficit(power) >= deficit:
            power += 1
        horizon = (1 << power) - 2
        greatest_horizon = max(greatest_horizon, horizon)
        greatest_roots = max(greatest_roots, len(roots))
        for prime, children, charge in next_rows(roots, budget, repeated, excluded, cutoff, horizon):
            new_abundance = abundance * Fraction(prime + 1, prime)
            if new_abundance < target:
                remaining = tuple(child for child in roots if child not in children)
                stack.append((prime, new_abundance, (*remaining, prime), budget // charge))
    return states, greatest_horizon, greatest_roots


def main():
    if not __debug__:
        raise RuntimeError('Run without Python optimisation')
    cases = (
        (25, 5, (7, 13), 10**18, 60, (64_971, (1 << 48) - 2, 9)),
        (121, 11, (31, 61), 10**12, 40, (2_010, (1 << 40) - 2, 8)),
        (343, 7, (), 10**18, 60, (1_518, (1 << 39) - 2, 7)),
    )
    for transfer, repeated, residual, precision, a_bound, expected in cases:
        target = Fraction(transfer, 1 << (transfer.bit_length() - 1))
        assert target * precision < (1 << (a_bound + 1)) + 1
        result = verify(transfer, repeated, residual, precision, expected[0])
        assert result == expected, (transfer, result, expected)
        print(f'D={transfer}: gap verified in {result[0]:,} states, a<={a_bound}')


if __name__ == '__main__':
    main()
