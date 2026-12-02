"""Check proper five- and six-row sources in the (13, 29) residual."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
CUNNINGHAM = run_path(str(DIRECTORY / 'erdos1052-fermat-five-cunningham-small-odd.py'))
TWO_LARGE = CUNNINGHAM['TWO_LARGE']
PAIR = TWO_LARGE['LAYER']['PAIR']
SOURCE = PAIR['SOURCE']
FACTOR = SOURCE['FACTOR']
ABUNDANCE = SOURCE['ABUNDANCE']
STAGES = (641, 205_441)
WIDTH = 5
EXPECTED_EXACT = {
    (641, 5): (321_652, 1_639_281, 301_900_933_547),
    (641, 6): (160_828, 1_669_175, 66_438_849_138_491),
    (205_441, 5): (160_623, 817_957, 174_715_975_771),
    (205_441, 6): (80_313, 830_026, 393_338_177_554),
}


def stage_parameters(seed):
    frozen_rows = {13: 1, 29: 1, 3: 2, 7: 2, 11: 2}
    target = Fraction(15_695_167_488, 15_664_838_125)
    if seed == 205_441:
        frozen_rows[641] = 2
        target /= ABUNDANCE(641**2)
    frozen_input = PAIR['ORDERED']['TWO_SIMPLE']['incoming_for'](frozen_rows, FACTOR)
    source_input = Counter({5: 4, 61: 1, seed: 2 if seed == 641 else 1})
    assert Counter({p: e for p, e in frozen_input.items() if p not in frozen_rows}) == source_input
    caps = {p: e - frozen_input[p] for p, e in frozen_rows.items()}
    assert {p: e for p, e in caps.items() if e} == TWO_LARGE['EXTERIOR_CAPS']
    return source_input, target, caps | dict.fromkeys(source_input, 0), frozen_rows.keys()


def verify_exact_source(seed, width):
    inputs, target, caps, frozen_bases = stage_parameters(seed)
    return_options = {}
    if seed == 641:
        returns = run_path(str(DIRECTORY / 'erdos1052-fermat-641-return-floors.py'))
        return_options = dict(return_floors=returns['verify'](),
                              residue_return_floors=returns['RESIDUE_FLOORS'])
    first_return = 237_169 if seed == 641 else 2 * seed - 1
    exponent_floors = {5: 7, 17: 3, 19: 4, seed: 4 if seed == 641 else 2}

    def least_exponent(prime, exponent):
        return PAIR['THIRTEEN']['first_exponent'](prime, exponent, 1)

    output_count = state_count = largest_limit = 0
    input_product = prod(p**e for p, e in inputs.items())
    for output in SOURCE['output_windows'](input_product, width, target, caps):
        try:
            states, limit = SOURCE['exclude_rows'](
                width, inputs, FACTOR(output), frozen_bases, exponent_floors,
                (seed, first_return), successor_coprime=1, least_exponent=least_exponent,
                residue_bound=True, **return_options)
        except AssertionError as error:
            raise AssertionError((seed, output, error.args)) from error
        output_count += 1
        state_count += states
        largest_limit = max(largest_limit, limit)
    result = output_count, state_count, largest_limit
    assert result == EXPECTED_EXACT[seed, width], (seed, width, result)
    print(f'Seed {seed}, width {width}: checked {output_count:,} outputs and {state_count:,} states, '
          f'with maximum next-row limit {largest_limit:,}.', flush=True)
    return result


def can_donate_to_five(prime):
    return prime % 5 in (2, 3) or (prime % 5 == 4 and prime % 4 == 1)


def second_row_floor(prime, exponent, seed, seeded_caps):
    # The single other ordinary row must make every extra copy of 5
    # if this recipient cannot send to 5 itself.
    floor = 0 if can_donate_to_five(prime) else 2 * 5**(exponent - 4) - 1
    if pow(5, exponent, prime**2) != prime**2 - 1:
        if all(pow(base, e, prime) != prime - 1
               for base, upper in seeded_caps.items() for e in range(2, upper + 1)):
            # This recipient needs a second incoming copy. It cannot supply itself.
            floor = max(floor, 2 * prime - 1)
    return floor


def seeded_exponent_caps(seed, target, input_product):
    bound = input_product
    for rows in range(WIDTH, 1, -1):
        bound *= rows * target * bound // 1
    caps = {}
    for base in (seed, 61):
        power = base
        while power <= bound:
            caps[base] = caps.get(base, 0) + 1
            power *= base
    return caps


def admits_output(seed, exponent, prime, floor, exterior, input_product, threshold):
    phase = min((exponent & -exponent).bit_length() - 1, 2)
    # Replace the generic cap for 5 and the two large rows with the
    # exact abundance of 5 and the specific floors for the ordinary rows.
    five_abundance = ABUNDANCE(5**exponent)
    generic_cap = ABUNDANCE(5**32) * ABUNDANCE((threshold + 1)**2)**2
    upper_multiplier = five_abundance * ABUNDANCE(prime**2) * ABUNDANCE(floor) / generic_cap
    seen_outputs = set()
    for low, low_scale, high, high_scale in TWO_LARGE['visible_bounds'](
            seed, phase, 2**WIDTH, input_product, threshold):
        lower = Fraction(low, low_scale) * five_abundance
        upper = Fraction(high, high_scale) * upper_multiplier
        first_multiplier = lower // exterior + 1
        first_multiplier += 1 - first_multiplier % 2
        for multiplier in range(first_multiplier, min(threshold - 1, upper // 1) // exterior + 1, 2):
            output = multiplier * exterior
            if output in seen_outputs:
                continue
            seen_outputs.add(output)
            if any(output % p == 0 for p in (5, 61, 641, seed)):
                continue
            if any(output % p**(cap + 1) == 0 for p, cap in TWO_LARGE['EXTERIOR_CAPS'].items()):
                continue
            return True
    return False


def verify_against_table(table):
    rows = CUNNINGHAM['read_table'](table)
    stage_rows = [entry for entry in CUNNINGHAM['STAGES'] if entry[1] == WIDTH]
    thresholds = {seed: 2**(width - WIDTH) * TWO_LARGE['OUTSIDE_CAP']
                  for seed, _, width, *_ in stage_rows}
    known = CUNNINGHAM['possible_factors'](rows, max(entry[3] for entry in stage_rows),
                                          min(thresholds.values()))
    witnesses = set()
    expected = {641: (145, 43), 205_441: (137, 41)}
    for seed, _, _, exponent_cap, _ in stage_rows:
        inputs, target, _, _ = stage_parameters(seed)
        input_product = prod(p**e for p, e in inputs.items())
        seeded_caps = seeded_exponent_caps(seed, target, input_product)
        threshold = thresholds[seed]
        old = []
        additional = []
        for exponent in range(7, exponent_cap + 1):
            divisor_layers = CUNNINGHAM['layer_divisors'](exponent)
            if exponent % 2 and exponent % 3 == 0 or seed == 205_441 and exponent % 64 == 32:
                continue
            if max(FACTOR(exponent)) >= 257 or len(divisor_layers) > (13 if seed == 641 else 12):
                continue
            primes = {p for divisor in divisor_layers for p in known[divisor]
                      if p > threshold and pow(5, exponent, p) == p - 1}
            if exponent >= 32 and len(primes) >= 2:
                old.append(exponent)
                witnesses.update(sorted(primes)[:2])
                continue
            exterior = prod(p for p in TWO_LARGE['EXTERIOR_CAPS'] if pow(5, exponent, p) == p - 1)
            choices = sorted(((second_row_floor(p, exponent, seed, seeded_caps), p) for p in primes),
                             reverse=True)
            for floor, prime in choices:
                if floor and not admits_output(seed, exponent, prime, floor, exterior,
                                               input_product, threshold):
                    witnesses.add(prime)
                    additional.append(exponent)
                    break
        assert (len(old), len(additional)) == expected[seed], (seed, len(old), len(additional))
        print(f'Seed {seed}: {len(old)} prior table exclusions and '
              f'{len(additional)} additional exponents.\n{additional}', flush=True)
    CUNNINGHAM['prove_primes'](witnesses)
    print(f'Certified {len(witnesses)} distinct prime witnesses with PARI/GP.', flush=True)


def main():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, choices=STAGES, help='Run the exact replay for one stage.')
    parser.add_argument('--width', type=int, choices=(5, 6), default=WIDTH)
    parser.add_argument('--table', type=Path, help='Run the optional comparison with the Cunningham table.')
    args = parser.parse_args()
    if args.table:
        verify_against_table(args.table)
        return
    for seed in STAGES if args.seed is None else (args.seed,):
        verify_exact_source(seed, args.width)


if __name__ == '__main__':
    main()
