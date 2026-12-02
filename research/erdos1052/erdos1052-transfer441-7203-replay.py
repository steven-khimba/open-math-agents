"""Exclude the binary transfers 441 and 7203 at every residual width."""

from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
BOUNDED_CHILDREN = run_path(str(HERE / 'erdos1052-uncapped-terminal-tail.py'))['bounded_children']
POSSIBLY_PRIME = run_path(str(HERE / 'erdos1052-pure-forest-gap.py'))['could_be_prime']


def terminal_deficit(power, budget):
    copies = 0
    for prime in (3, 7):
        while budget % prime == 0:
            budget //= prime
            copies += 1
    assert budget == 1
    return Fraction(4 + 2 * copies, 1 << power)


def verify(transfer, expected):
    target = Fraction(transfer, 1 << (transfer.bit_length() - 1))
    lower = target - Fraction(1, 100)
    assert transfer > 100 * target
    divisors = tuple(value for value in range(1, transfer + 1) if transfer % value == 0)
    stack = [(3, Fraction(1), (), transfer)]
    states = horizon_max = roots_max = 0
    while stack:
        last, abundance, roots, budget = stack.pop()
        states += 1
        assert abundance < lower and states <= expected[0]
        cutoff = max(last, int(abundance / (target - abundance)))
        deficit = 1 - abundance / lower
        power = (cutoff + 1).bit_length()
        if Fraction(2 * len(roots), cutoff + 1) + terminal_deficit(power - 1, budget) < deficit:
            continue
        while Fraction(2 * len(roots), 1 << power) + terminal_deficit(power, budget) >= deficit:
            power += 1
        horizon = (1 << power) - 2
        horizon_max = max(horizon_max, horizon)
        roots_max = max(roots_max, len(roots))
        for child_product, children in BOUNDED_CHILDREN(roots, (horizon + 1) // 2):
            for charge in divisors:
                if budget % charge:
                    continue
                odd = child_product * charge
                p1 = odd << max(1, ((cutoff + 1) // odd).bit_length())
                while p1 <= horizon + 1:
                    p = p1 - 1
                    if p not in (3, 7) and POSSIBLY_PRIME(p):
                        weight = abundance * Fraction(p + 1, p)
                        if weight < target:
                            remaining = tuple(child for child in roots if child not in children)
                            stack.append((p, weight, (*remaining, p), budget // charge))
                    p1 *= 2
    assert (states, horizon_max, roots_max) == expected
    print(f'D={transfer}: gap of 1/100 verified in {states} states')


def main():
    if not __debug__:
        raise RuntimeError('Run without Python optimisation')
    assert 441 == prod((3**2, 7**2)) and 7203 == prod((3, 7**4))
    verify(441, (721, 4094, 6))
    verify(7203, (95, 126, 4))


if __name__ == '__main__':
    main()
