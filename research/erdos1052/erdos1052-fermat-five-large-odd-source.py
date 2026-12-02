"""Exclude large odd prime divisors on 5 in finite proper-source regimes."""

from collections import Counter
from math import prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
LAYER = run_path(str(DIRECTORY / 'erdos1052-fermat-five-layer-budget.py'))
PAIR = LAYER['PAIR']
SOURCE = PAIR['SOURCE']
FACTOR = PAIR['FACTOR']


def verify_phase(seed, seed_exponent, seed_floor, first_return, size, multiplier, exponent_cap,
                 ordinary_floor, expected, return_options):
    fixed = {13: 1, 29: 1, 3: 2, 7: 2, 11: 2}
    if seed == 205_441:
        fixed[641] = 2
    target = PAIR['ORDERED']['TARGET'] / prod(PAIR['ABUNDANCE'](p**e) for p, e in fixed.items())
    incoming = PAIR['ORDERED']['TWO_SIMPLE']['incoming_for'](fixed, FACTOR)
    inputs = Counter({5: 4, 61: 1, seed: seed_exponent})
    assert Counter({p: e for p, e in incoming.items() if p not in fixed}) == inputs
    caps = {p: e - incoming[p] for p, e in fixed.items()} | dict.fromkeys(inputs, 0)
    input_product = prod(p**e for p, e in inputs.items())
    assert 2 * 257 * 500_000_000 * ordinary_floor**(size - 3) < 5**(256 * multiplier)
    exterior_factor = (5**multiplier + 1) // 2
    assert exterior_factor in fixed

    def least_exponent(prime, exponent):
        return PAIR['THIRTEEN']['first_exponent'](prime, exponent, 1)

    def allowed(prime, exponent, rows):
        if prime != 5:
            return True
        if rows != 1 or exponent > exponent_cap or exponent % multiplier:
            return False
        candidate = exponent // multiplier
        return candidate >= 257 and FACTOR(candidate) == {candidate: 1}

    searches = []
    for output in SOURCE['output_windows'](input_product, size, target, caps):
        if output % exterior_factor:
            continue
        searches.append(SOURCE['exclude_rows'](size, inputs, FACTOR(output), fixed.keys(),
                                               {5: 257 * multiplier, 17: 3, 19: 4, seed: seed_floor},
                                               (seed, first_return), successor_coprime=1,
                                               least_exponent=least_exponent, residue_bound=True,
                                               ordinary_floor=ordinary_floor, row_allowed=allowed,
                                               **return_options))
    result = len(searches), sum(visits for visits, _ in searches), max(bound for _, bound in searches)
    assert result == expected, (seed, size, multiplier, result)
    print(f'Seed {seed}, size {size}, multiple {multiplier}: excluded {result[0]:,} outputs in {result[1]:,} states.',
          flush=True)


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    LAYER['verify']()
    return_certificate = run_path(str(DIRECTORY / 'erdos1052-fermat-641-return-floors.py'))
    return_options = dict(return_floors=return_certificate['verify'](),
                          residue_return_floors=return_certificate['RESIDUE_FLOORS'])
    verify_phase(205_441, 1, 2, 410_881, 6, 1, 440, 10**55, (20_081, 141_686, 236_002_906_532), {})
    verify_phase(641, 2, 4, 237_169, 6, 1, 453, 10**55, (40_211, 284_415, 299_885_441_832), return_options)
    verify_phase(641, 2, 4, 237_169, 7, 2, 844, 10**86, (5_743, 399_828, 1_728_258_638_826), return_options)


if __name__ == '__main__':
    verify()
