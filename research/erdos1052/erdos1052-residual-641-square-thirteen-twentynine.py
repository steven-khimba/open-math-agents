"""Exclude 5^4 in the Fermat pair with simple rows (13, 29)."""

from collections import Counter
from fractions import Fraction
from math import prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
SOURCE = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen-source.py'))
THIRTEEN = run_path(str(DIRECTORY / 'erdos1052-residual-641-square-thirteen.py'))
ORDERED = SOURCE['ORDERED']
FACTOR = SOURCE['FACTOR']
ABUNDANCE = SOURCE['ABUNDANCE']
SEED = 641


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    primes = tuple(p for p in range(3, THIRTEEN['TABLE_LIMIT'], 2) if FACTOR(p) == {p: 1})
    fixed, floors = THIRTEEN['propagate'](29, primes, FACTOR)
    assert fixed == {13: 1, 29: 1, 3: 2, 7: 2}
    fixed = fixed | {5: 4}
    incoming = ORDERED['TWO_SIMPLE']['incoming_for'](fixed, FACTOR)
    target = ORDERED['TARGET'] / prod(ABUNDANCE(p**e) for p, e in fixed.items())
    assert incoming[5] == fixed[5]
    assert THIRTEEN['remaining_upper'](19 - len(fixed), primes, incoming, fixed,
                                       floors | {11: 3}, 5) < target
    fixed = fixed | {11: 2}
    incoming = ORDERED['TWO_SIMPLE']['incoming_for'](fixed, FACTOR)
    assert {p: e for p, e in incoming.items() if p not in fixed} == {61: 1, 313: 1, SEED: 2}
    assert target / ABUNDANCE(11**2) == Fraction(7_847_583_744, 7_844_950_933)

    search = ORDERED['branch']
    first = THIRTEEN['first_exponent']
    result = search(fixed | {SEED: 2}, {}, FACTOR, first)
    assert result == (28_782, 2_668_425_432_284), result
    assert incoming[3] + FACTOR((SEED**3 + 1) // 2)[3] > fixed[3]

    classes = ((1, 5, (18_843, 1_844_408_698_557)),
               (2, 6, (18_466, 1_838_152_643_998)),
               (4, 4, (2_974, 26_959_797_553)),
               (8, 8, (1_776, 3_009_464_528)),
               (16, 16, (217, 57_231_736)),
               (32, 32, (2_974, 20_798_834_015)))
    for divisor, minimum, expected in classes:
        supply = SOURCE['known_successor'](divisor)
        result = search(fixed, {}, FACTOR, first, relaxed_row=(SEED, minimum), known_successor=supply)
        assert result == expected, (divisor, result)
        print(f'Excluded odd multiples of {divisor} from exponent {minimum} in {result[0]:,} states.', flush=True)

    # An exponent divisible by 64 can only send to bases 1 modulo 128.
    # Neither the fixed bases nor 61 or 313 qualify, and 641 cannot self-supply.
    assert all(p % 128 != 1 for p in fixed.keys() | {61, 313})
    minimum_value = 858_595_067_816_644_669
    assert 2 * (minimum_value - 1)**10 < SEED**64 + 1
    result = search(fixed, {}, FACTOR, first,
                    relaxed_row=(SEED, 64), anonymous_row=(minimum_value, 128))
    assert result == (26_318, 4_167_852_659_283), result
    print('The remaining multiples of 64 fail in 26,318 states. The pair (13, 29) excludes 5^4.')
    verify_remaining_shapes(primes)


def verify_remaining_shapes(primes):
    fixed, floors = THIRTEEN['propagate'](29, primes, FACTOR)
    target = ORDERED['TARGET'] / prod(ABUNDANCE(p**e) for p, e in fixed.items())
    incoming = ORDERED['TWO_SIMPLE']['incoming_for'](fixed, FACTOR)
    assert THIRTEEN['remaining_upper'](19 - len(fixed), primes, incoming, fixed,
                                       floors | {5: 7, 11: 3, 17: 3}, 1) < target
    assert ABUNDANCE(11**2) * ABUNDANCE(17**2) > target
    assert ABUNDANCE(11**2) * ABUNDANCE(19**2) > target
    incoming_with_17 = ORDERED['TWO_SIMPLE']['incoming_for'](fixed | {17: 2}, FACTOR)
    assert incoming_with_17[29] == fixed[29] and (5**7 + 1) % 29 == 0
    eleven_shape = fixed | {11: 2}
    fixed = fixed | {17: 2}
    first = THIRTEEN['first_exponent']
    search = ORDERED['branch']
    classes = ((1, 7, (2_504, 9_788_973_706)), (2, 10, (133, 533_968)),
               (4, 12, (532, 9_622_489)), (8, 8, (495, 45_461_451)),
               (16, 16, (145, 1_847_139)), (32, 32, (143, 812_027)),
               (64, 64, (498, 9_568_612)), (128, 128, (565, 9_568_612)))
    listed_factors = {32: (641, 75_068_993, 241_931_001_601), 64: (769,), 128: (257,)}
    for divisor, minimum, expected in classes:
        value = (5**divisor + 1) // 2
        if divisor in listed_factors:
            primes_known = listed_factors[divisor]
            assert value % prod(primes_known) == 0
            assert all(FACTOR(p) == {p: 1} for p in primes_known)
            supply = Counter(dict.fromkeys(primes_known, 1))
        else:
            supply = FACTOR(value)
        result = search(fixed, floors, FACTOR, first, relaxed_row=(5, minimum),
                        known_successor=supply, discrete_relaxation=True)
        assert result == expected, (divisor, result)
    # For multiples of 256, outgoing primes are 1 modulo 512. The 13
    # remaining rows include 641, which is not a possible recipient.
    assert all(p % 512 != 1 for p in fixed.keys() | {641})
    minimum_value = 5**20
    assert 2 * minimum_value**12 < 5**256 + 1
    result = search(fixed, floors, FACTOR, first,
                    relaxed_row=(5, 256), anonymous_row=(minimum_value, 512))
    assert result == (487, 8_201_668), result
    print('The 17² shape fails for every exponent on 5. The remaining pair requires 11², but excludes 17² and 19².')
    verify_source(eleven_shape)


def verify_source(fixed):
    incoming = ORDERED['TWO_SIMPLE']['incoming_for'](fixed, FACTOR)
    target = ORDERED['TARGET'] / prod(ABUNDANCE(p**e) for p, e in fixed.items())
    width = 19 - len(fixed)
    caps = {p: e - incoming[p] for p, e in fixed.items()}
    assert {p: e for p, e in incoming.items() if p not in fixed} == {5: 4, 61: 1, SEED: 2}
    assert (target, width) == (Fraction(15_695_167_488, 15_664_838_125), 14)
    windows = SOURCE['output_windows']
    for product in (1, 61):
        assert all(not tuple(windows(product, k, target, caps)) for k in range(1, width + 1))
    assert tuple(windows(5**4, 1, target, caps)) == (313,)
    assert all(not tuple(windows(5**4, k, target, caps)) for k in range(2, width + 1))

    def least_exponent(prime, exponent):
        return THIRTEEN['first_exponent'](prime, exponent, 1)

    seeds = Counter({5: 4, 61: 1})
    results = {}
    for k in range(2, width):
        outputs = tuple(windows(5**4 * 61, k, target, caps))
        if not outputs:
            continue
        replays = [SOURCE['exclude_rows'](k, seeds, FACTOR(output), fixed.keys() | {SEED},
                                          {5: 7, 17: 3, 19: 4}, successor_coprime=1,
                                          least_exponent=least_exponent) for output in outputs]
        results[k] = (len(outputs), sum(visits for visits, _ in replays), max(bound for _, bound in replays))
    assert results == {2: (8, 8, 5854), 3: (4, 5, 7254), 4: (2, 13, 8_025_104),
                       5: (1, 6, 37_642), 8: (1, 620, 215_910_716)}, results
    print('The remaining pair has a unique source containing 641 and reaching 5 and 61.')
    verify_lone_sources(fixed, target, caps, width, least_exponent)


def verify_lone_sources(fixed, target, caps, width, least_exponent):
    successor = (SEED**2 + 1) // 2
    assert successor == 205_441 and FACTOR(successor) == {successor: 1}
    assert ABUNDANCE(SEED**4) * ABUNDANCE(2 * SEED**2 - 1) < Fraction(SEED**2 + 3, SEED**2)
    assert ABUNDANCE(successor**2) * ABUNDANCE(2 * successor - 1) < Fraction(successor + 3, successor)
    stages = ((SEED, 2, 4, SOURCE['FIRST_RETURN'], fixed, target, caps, width, (85, 332, 3_555_595)),
              (successor, 1, 2, 2 * successor - 1, fixed | {SEED: 2}, target / ABUNDANCE(SEED**2),
               caps | {SEED: 0}, width - 1, (42, 143, 352_163)))
    for seed, power, floor, first_return, occupied, abundance, capacity, rows, expected in stages:
        searches = []
        for size in range(3, rows - 1):
            for output in SOURCE['output_windows'](seed**power, size, abundance, capacity):
                searches.append(SOURCE['exclude_rows'](size, Counter({seed: power}), FACTOR(output),
                                                      occupied.keys() | {5, 61}, {seed: floor},
                                                      (seed, first_return), successor_coprime=1,
                                                      least_exponent=least_exponent))
        result = len(searches), sum(visits for visits, _ in searches), max(bound for _, bound in searches)
        assert result == expected, (seed, result)
        verify_sixtyone_sources(seed, power, floor, first_return, occupied, abundance, capacity, rows, least_exponent)
        verify_source_requires_sixtyone(seed, power, floor, first_return, occupied, abundance, capacity,
                                       rows, least_exponent)
    print('The lone input 641² forces its singleton; the follow-on source of 205441 requires another seed.')
    print('In either stage the source contains both 5 and 61.')
    verify_large_proper_sources(fixed, target, caps, width, successor, least_exponent)


def verify_sixtyone_sources(seed, power, floor, first_return, fixed, target, caps, width, least_exponent):
    exclude = SOURCE['exclude_rows']
    windows = SOURCE['output_windows']
    source_inputs = Counter({seed: power, 61: 1})
    source_product = seed**power * 61
    floors = {5: 7, 17: 3, 19: 4, seed: floor}
    source_results = []
    complement_results = []
    complement_count = 0
    for size in range(2, width):
        cap = min(target, ABUNDANCE(seed**floor) * ABUNDANCE(61**2)) if size == 2 else target
        remaining = width - size
        for output in windows(source_product, size, cap, caps):
            emission = FACTOR(output)
            if remaining > 5:
                result = exclude(size, source_inputs, emission, fixed.keys() | {5}, floors,
                                 (seed, first_return), successor_coprime=1, least_exponent=least_exponent)
                source_results.append(result)
                continue
            complement_count += 1
            complement_inputs = Counter({5: 4}) + Counter({p: e for p, e in emission.items() if p not in fixed})
            outside = fixed.keys() | {seed, 61}
            if len(complement_inputs) > remaining or complement_inputs.keys() & outside:
                continue
            complement_outputs = Counter({p: e - emission[p] for p, e in caps.items() if e > emission[p]})
            result = exclude(remaining, complement_inputs, complement_outputs, outside, floors,
                             successor_coprime=1, least_exponent=least_exponent)
            complement_results.append(result)
    expected_source = {641: (5_886, 34_486, 335_529_058_851),
                       205_441: (2_893, 11_573, 30_986_973_031)}
    count = len(source_results)
    visits = sum(n for n, _ in source_results)
    maximum = max(bound for _, bound in source_results)
    assert (count, visits, maximum) == expected_source[seed], (seed, count, visits, maximum)
    assert (complement_count, len(complement_results), sum(visits for visits, _ in complement_results),
            max(bound for _, bound in complement_results)) == (81, 76, 406, 31_922_907)


def verify_source_requires_sixtyone(seed, power, floor, first_return, fixed, target, caps, width, least_exponent):
    # In a two-row source the central seed cannot supply 5, so the
    # source needs another row to raise the exponent on 5 above four.
    assert seed % 5 == 1
    inputs = Counter({seed: power, 5: 4})
    input_product = seed**power * 5**4
    caps = caps | {seed: 0, 5: 0}
    floors = {5: 7, 17: 3, 19: 4, seed: floor}
    common = dict(successor_coprime=1, least_exponent=least_exponent, residue_bound=True)
    return_options = {}
    if seed == SEED:
        return_certificate = run_path(str(DIRECTORY / 'erdos1052-fermat-641-return-floors.py'))
        return_options = dict(return_floors=return_certificate['verify'](),
                              residue_return_floors=return_certificate['RESIDUE_FLOORS'])

    sources = []
    complements = []
    complement_windows = 0
    for size in range(3, width):
        remaining = width - size
        for output in SOURCE['output_windows'](input_product, size, target, caps):
            emission = FACTOR(output)
            if size <= 6:
                result = SOURCE['exclude_rows'](size, inputs, emission, fixed.keys() | {61}, floors,
                                                 (seed, first_return), **common, **return_options)
                sources.append(result)
                continue
            complement_windows += 1
            complement_inputs = Counter({61: 1}) + Counter({p: e for p, e in emission.items() if p not in fixed})
            outside = fixed.keys() | {seed, 5}
            if len(complement_inputs) > remaining or complement_inputs.keys() & outside:
                continue
            complement_outputs = Counter({p: e - emission[p] for p, e in caps.items() if e > emission[p]})
            result = SOURCE['exclude_rows'](remaining, complement_inputs, complement_outputs, outside, floors,
                                             **common)
            complements.append(result)

    stats = (len(sources), sum(visits for visits, _ in sources), max(bound for _, bound in sources),
             complement_windows, len(complements), sum(visits for visits, _ in complements),
             max(bound for _, bound in complements))
    expected = {641: (40_207, 193_639, 575_192_512_577, 2_657, 2_611, 76_768, 12_875_846_368_345),
                205_441: (20_078, 94_663, 254_274_759_655, 1_316, 1_270, 9_451, 173_939_865_740)}
    assert stats == expected[seed], (seed, stats)
    print(f'No source contains {seed} and 5 while omitting 61.', flush=True)
    verify_small_all_seed_sources(seed, power, floor, first_return, fixed, caps, common, return_options)


def verify_small_all_seed_sources(seed, power, floor, first_return, fixed, caps, common, return_options):
    # Neither the central seed nor 61 can supply 5. This excludes
    # three rows, and makes the additional row at width four a donor
    # of at least three powers of 5.
    assert seed % 5 == 61 % 5 == 1
    donor_floor = 193**2
    for candidate in range(2 * 5**3 - 1, donor_floor, 2 * 5**3):
        if candidate % 4 == 1:
            powers = FACTOR(candidate)
            assert len(powers) != 1 or next(iter(powers.values())) == 1

    introduced_by_square = (61**2 + 1) // 2
    assert FACTOR(introduced_by_square) == {introduced_by_square: 1}
    assert introduced_by_square % 5 == 1
    # The sole added row cannot be this prime, so the successor of
    # 61 squared, when present, leaves the component entirely.
    inputs = Counter({seed: power, 5: 4, 61: 1})
    input_product = seed**power * 5**4 * 61
    caps = caps | {seed: 0, 5: 0, 61: 0}
    expected = {(641, 2): (55, 63, 4_986_494), (641, 3): (14_635, 15_082, 16_164_807_112),
                (205_441, 2): (27, 31, 545_229), (205_441, 3): (7_321, 7_512, 8_348_890_454)}
    for minimum_61 in (2, 3):
        limit = (ABUNDANCE(seed**floor) * ABUNDANCE(5**7)
                 * ABUNDANCE(61**minimum_61) * ABUNDANCE(donor_floor))
        floors = {5: 7, 17: 3, 19: 4, seed: floor, 61: minimum_61}
        searches = []
        for output in SOURCE['output_windows'](input_product, 4, limit, caps):
            if minimum_61 == 2 and output % introduced_by_square:
                continue
            searches.append(SOURCE['exclude_rows'](4, inputs, FACTOR(output), fixed.keys(), floors,
                                                   (seed, first_return), **common, **return_options))
        stats = len(searches), sum(visits for visits, _ in searches), max(bound for _, bound in searches)
        assert stats == expected[seed, minimum_61], (seed, minimum_61, stats)
    print(f'A source with {seed}, 5 and 61 has at least five rows.', flush=True)


def verify_large_proper_sources(fixed, target, caps, width, successor, least_exponent):
    caps = caps | {SEED: 0, 5: 0, 61: 0}
    input_product = SEED**2 * 5**4 * 61
    outside = fixed.keys() | {SEED, 5, 61}
    floors = {17: 3, 19: 4}
    windows = SOURCE['output_windows']
    expected = {1: (1_259, 526, 526, 0), 2: (2_514, 2_245, 2_245, 3_831_828),
                3: (5_025, 5_001, 6_384, 8_475_071), 4: (10_046, 10_046, 22_485, 2_845_451_280),
                5: (20_103, 20_103, 99_699, 124_549_198_555),
                6: (40_213, 40_213, 654_133, 8_255_934_042_430)}
    for remaining, stats in expected.items():
        outputs = tuple(windows(input_product, width - remaining, target, caps))
        after = windows(successor * 5**4 * 61, width - 1 - remaining, target / ABUNDANCE(SEED**2),
                        caps | {successor: 0})
        # Removing the singleton leaves the same complement ratio and
        # only tightens its possible outgoing products and forbidden bases.
        assert set(after) <= set(outputs)
        searches = []
        for output in outputs:
            emission = FACTOR(output)
            inputs = Counter({p: e for p, e in emission.items() if p not in fixed})
            if len(inputs) > remaining or inputs.keys() & outside:
                continue
            outgoing = Counter({p: e - emission[p] for p, e in caps.items() if e > emission[p]})
            searches.append(SOURCE['exclude_rows'](remaining, inputs, outgoing, outside, floors,
                                                   successor_coprime=1, least_exponent=least_exponent,
                                                   residue_bound=True))
        replay = (len(outputs), len(searches), sum(visits for visits, _ in searches),
                  max(bound for _, bound in searches))
        assert replay == stats, (remaining, replay)
    print('No proper all-seed source leaves six or fewer rows outside.', flush=True)


if __name__ == '__main__':
    verify()
