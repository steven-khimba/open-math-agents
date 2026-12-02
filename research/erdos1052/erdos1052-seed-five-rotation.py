"""Constrain low residues of three seed-five roots with one charge."""

from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).parent
WEIGHTED = run_path(str(DIRECTORY / 'erdos1052-three-charged-prefix.py'))
Arm = WEIGHTED['Arm']
PRIMES = WEIGHTED['PRIMES']
NONZERO = WEIGHTED['NONZERO']
extend = WEIGHTED['extend']
endpoint_mask = WEIGHTED['endpoint_mask']
multiply_masks = WEIGHTED['multiply_masks']
members = WEIGHTED['members']
seed_exponent_masks = lru_cache(maxsize=1)(WEIGHTED['exponent_masks'])
UNIT_ENDING = extend(Arm(1, 0, NONZERO, 1), 1, 1)
TWO_UNITS = extend(UNIT_ENDING, 2, 1)
THREE_UNITS = extend(TWO_UNITS, 3, 1)
CHARGED_AT_THREE = extend(UNIT_ENDING, 3, 5)
CHARGED_AT_FOUR = extend(TWO_UNITS, 4, 5)
LOW_AT_FOUR = extend(UNIT_ENDING, 4, 1)
CHARGED_AT_FIVE = extend(UNIT_ENDING, 5, 5)
FOUR_UNITS = extend(THREE_UNITS, 4, 1)
FIVE_UNITS = extend(FOUR_UNITS, 5, 1)
REMAINING_MOD64 = {(1, 1, 13), (1, 33, 45), (13, 33, 33), (33, 49, 61), (45, 49, 49)}
AFTER_EARLY_FREEZES_MOD64 = {(1, 1, 13), (13, 33, 33), (33, 49, 61)}
MOD128_AFTER_EARLY_FREEZES = {(1, 1, 77), (1, 13, 65), (13, 97, 97), (61, 97, 113)}


def is_frozen(arm):
    return any(mask == 1 << (p - 1)
               for p, mask in zip(PRIMES, arm.residue_masks, strict=True))


def first_charge_prefixes(charge_position):
    states = {(UNIT_ENDING, TWO_UNITS, TWO_UNITS),
              (UNIT_ENDING, THREE_UNITS, THREE_UNITS)}
    for position in range(4, charge_position):
        states = pure_triple_extensions(states, position)
    return charged_triple_extensions(states, charge_position)


def charged_triple_extensions(states, position):
    next_states = set()
    for arms in states:
        left, middle, right = (arm.shift for arm in arms)
        parity = ((5 * left * middle * right + 1) >> position) & 1
        for i, j in product((0, 1), repeat=2):
            bits = (i, j, parity ^ i ^ j)
            for charged_index, (chosen, marked) in enumerate(zip(arms, bits, strict=True)):
                if not marked or (position <= 22 and (position - chosen.last_marker) % 2):
                    continue
                candidates = [
                    extend(arm, position, 5 if index == charged_index else 1) if marked else arm
                    for index, (arm, marked) in enumerate(zip(arms, bits, strict=True))
                ]
                if None not in candidates and sum(map(is_frozen, candidates)) < 2:
                    charged = candidates.pop(charged_index)
                    next_states.add((charged, *sorted(candidates)))
    return next_states


def pair_with_frozen_shift(frozen_shift, first_arm, second_arm, start, precision):
    seed = 5 * frozen_shift
    states = {tuple(sorted((first_arm, second_arm)))}
    peak = 1
    for position in range(start, precision):
        after = set()
        for left, right in states:
            available = left.multiplier * right.multiplier == 1
            parity = ((seed * left.shift * right.shift + 1) >> position) & 1
            for first in (0, 1):
                bits = (first, parity ^ first)
                options = []
                for arm, marked in zip((left, right), bits, strict=True):
                    if not marked:
                        options.append((arm,))
                        continue
                    steps = [extend(arm, position, 1)]
                    if available and (position > 22 or (position - arm.last_marker) % 2 == 0):
                        steps.append(extend(arm, position, 5))
                    options.append(tuple(step for step in steps if step is not None))
                for a, b in product(*options):
                    if a.multiplier * b.multiplier <= 5:
                        after.add(tuple(sorted((a, b))))
        states = after
        peak = max(peak, len(states))
        if not states:
            return position + 1, peak
    raise AssertionError('The pair adjacent to the frozen shift survived.')


@lru_cache(maxsize=131072)
def endpoint_masks(arm):
    return tuple(endpoint_mask(arm, i, p) for i, p in enumerate(PRIMES))


@lru_cache(maxsize=131072)
def product_exponents(index, left, middle, right):
    _, masks_by_prime = seed_exponent_masks(2)
    prime = PRIMES[index]
    pair = multiply_masks(left, middle, prime)
    possible = multiply_masks(pair, right, prime)
    result = 0
    for residue in members(possible):
        result |= masks_by_prime[index].get(residue, 0)
    return result


def compatible_exponents(arms):
    masks = tuple(map(endpoint_masks, arms))
    exponents, _ = seed_exponent_masks(2)
    for index, full in enumerate(NONZERO):
        roots = sorted(arm[index] for arm in masks)
        if not roots[0]:
            return False
        if full in roots:
            continue
        exponents &= product_exponents(index, *roots)
        if not exponents:
            return False
    return True


def triple_with_fixed_charge(charged, first_pure, second_pure, start, precision):
    states = {(charged, *sorted((first_pure, second_pure)))}
    peak = 1
    for position in range(start, precision):
        advances = {}
        candidates = set()
        for arms in states:
            for arm in arms:
                if arm not in advances:
                    advances[arm] = extend(arm, position, 1)
            left, middle, right = (arm.shift for arm in arms)
            parity = ((5 * left * middle * right + 1) >> position) & 1
            for i, j in product((0, 1), repeat=2):
                bits = (i, j, parity ^ i ^ j)
                a, b, c = (advances[arm] if marked else arm
                           for arm, marked in zip(arms, bits, strict=True))
                if a is not None and b is not None and c is not None:
                    candidates.add((a, *sorted((b, c))))
        states = {candidate for candidate in candidates
                  if sum(map(is_frozen, candidate)) < 2 and compatible_exponents(candidate)}
        peak = max(peak, len(states))
        if not states:
            return position + 1, peak
    raise AssertionError('The triple with a fixed charge survived.')


def reject_prefix(arms, start, pair_precision, triple_precision):
    frozen = [arm for arm in arms if is_frozen(arm)]
    if frozen:
        first, second = [arm for arm in arms if arm != frozen[0]]
        return 'pair', pair_with_frozen_shift(frozen[0].shift, first, second, start, pair_precision)
    return 'triple', triple_with_fixed_charge(*arms, start, triple_precision)


def verify_charge_position(position, pair_summary, triple_summary, allowed_residues=None):
    results_by_kind = {'pair': [], 'triple': []}
    for arms in sorted(first_charge_prefixes(position)):
        residues = tuple(sorted(-arm.shift % 64 for arm in arms))
        if allowed_residues is not None and residues not in allowed_residues:
            continue
        kind, result = reject_prefix(arms, position + 1, pair_summary[1], triple_summary[1])
        results_by_kind[kind].append(result)
    pair_results, triple_results = results_by_kind['pair'], results_by_kind['triple']
    for results, expected in ((pair_results, pair_summary), (triple_results, triple_summary)):
        assert (len(results), max(depth for depth, _ in results),
                max(peak for _, peak in results)) == expected
    print(f'First charge at {position}: rejected all {len(pair_results) + len(triple_results)} '
          f'prefixes by {max(pair_summary[1], triple_summary[1])} bits.', flush=True)


def charged_rescues(held, first_other, second_other, start, earliest_charge, precision):
    states = {tuple(sorted((first_other, second_other)))}
    cases = []
    for position in range(start, precision):
        next_states = set()
        charged_prefixes = set()
        charge = None
        if position >= earliest_charge and (position > 22 or (position - held.last_marker) % 2 == 0):
            charge = extend(held, position, 5)
        for left, right in states:
            parity = ((5 * held.shift * left.shift * right.shift + 1) >> position) & 1
            for left_marked in (0, 1):
                first = extend(left, position, 1) if left_marked else left
                if first is None:
                    continue
                right_marked = parity ^ left_marked
                second = extend(right, position, 1) if right_marked else right
                if second is not None:
                    next_states.add(tuple(sorted((first, second))))
                if charge is not None:
                    second = right if right_marked else extend(right, position, 1)
                    if second is not None and sum(map(is_frozen, (charge, first, second))) < 2:
                        charged_prefixes.add((charge, *sorted((first, second))))
        cases.extend((position, arms) for arms in sorted(charged_prefixes))
        states = next_states
        if not states:
            return position + 1, cases
    raise AssertionError('The uncharged pair beside the held arm survived.')


def verify_high_phase_25():
    low_marked = extend(UNIT_ENDING, 5, 1)
    high_marked = extend(TWO_UNITS, 5, 1)
    assert pair_with_frozen_shift(low_marked.shift, TWO_UNITS, TWO_UNITS, 6, 29) == (29, 22)
    assert pair_with_frozen_shift(high_marked.shift, UNIT_ENDING, TWO_UNITS, 6, 62) == (62, 151)

    depth, cases = charged_rescues(high_marked, UNIT_ENDING, TWO_UNITS, 6, 11, 34)
    assert depth == 34
    pair_results = []
    triple_results = []
    for position, arms in cases:
        kind, result = reject_prefix(arms, position + 1, 63, 162)
        if kind == 'pair':
            pair_results.append(result)
        else:
            triple_results.append((position, *result))
    assert (len(pair_results), max(depth for depth, _ in pair_results),
            max(peak for _, peak in pair_results)) == (34, 63, 30)
    assert triple_results == [
        (11, 157, 35640),
        (13, 130, 2308),
        (15, 129, 925),
        (19, 132, 1356),
        (23, 162, 3334),
    ]
    print('Residues (29,25,25) mod 32: rejected all branches.', flush=True)


def pure_triple_extensions(states, position):
    next_states = set()
    for arms in states:
        left, middle, right = (arm.shift for arm in arms)
        parity = ((5 * left * middle * right + 1) >> position) & 1
        for i, j in product((0, 1), repeat=2):
            bits = (i, j, parity ^ i ^ j)
            next_arms = tuple(extend(arm, position, 1) if marked else arm
                              for arm, marked in zip(arms, bits, strict=True))
            if None not in next_arms:
                next_states.add(tuple(sorted(next_arms)))
    return next_states


def remaining_phase_shifts():
    states = {(UNIT_ENDING, THREE_UNITS, THREE_UNITS)}
    for position in (4, 5):
        states = pure_triple_extensions(states, position)
    return states


def verify_remaining_mod64():
    pairs = []
    doubles = 0
    residues = set()
    mod3 = PRIMES.index(3)
    for arms in remaining_phase_shifts():
        frozen = [arm for arm in arms if arm.residue_masks[mod3] == 1 << 2]
        if len(frozen) >= 2:
            doubles += 1
        elif frozen:
            first, second = [arm for arm in arms if arm != frozen[0]]
            pairs.append(pair_with_frozen_shift(frozen[0].shift, first, second, 6, 50))
        else:
            residues.add(tuple(sorted(-arm.shift % 64 for arm in arms)))
    assert doubles == 2
    assert sorted(pairs) == [(27, 13), (40, 37), (50, 38)]
    assert residues == REMAINING_MOD64
    print('Remaining sorted endpoint residues modulo 64:', sorted(residues), flush=True)


def frozen_only_at_five(arm):
    return tuple(p for p, mask in zip(PRIMES, arm.residue_masks, strict=True)
                 if mask == 1 << (p - 1)) == (5,)


def rejection_summary(results):
    return (len(results), max((depth for depth, _ in results), default=0),
            max((peak for _, peak in results), default=0))


def check_summary(actual, expected):
    assert all(wanted is None or value == wanted for value, wanted in zip(actual, expected, strict=True))


def verify_early_freezes(residues, prefix_position=5):
    states = remaining_phase_shifts()
    for position in range(6, prefix_position + 1):
        states = pure_triple_extensions(states, position)
    modulus = 1 << (prefix_position + 1)
    states = {arms for arms in states if tuple(sorted(-arm.shift % modulus for arm in arms)) == residues}
    assert len(states) == 1
    permanent_pairs = []
    doubles = 0
    rescue_depths = []
    rescue_pairs = []
    rescue_triples = []
    last_pure_position = None
    for position in range(prefix_position, 9):
        next_states = set()
        if position > prefix_position:
            states = pure_triple_extensions(states, position)
        for arms in sorted(states):
            frozen = sorted((arm for arm in arms if is_frozen(arm)),
                            key=lambda arm: (frozen_only_at_five(arm), arm))
            if not frozen:
                next_states.add(arms)
                continue
            if sum(not frozen_only_at_five(arm) for arm in frozen) >= 2:
                doubles += 1
                continue
            held = frozen[0]
            remaining = list(arms)
            remaining.remove(held)
            permanent_pairs.append(pair_with_frozen_shift(held.shift, *remaining, position + 1, 63))
            if frozen_only_at_five(held):
                depth, cases = charged_rescues(held, *remaining, position + 1, 15, 39)
                rescue_depths.append(depth)
                for charge_position, charged_arms in cases:
                    kind, result = reject_prefix(charged_arms, charge_position + 1, 61, 115)
                    if kind == 'pair':
                        rescue_pairs.append(result)
                    else:
                        rescue_triples.append((charge_position, *result))
        states = next_states
        if not states:
            last_pure_position = position
            break
    assert last_pure_position is not None
    return (last_pure_position, rejection_summary(permanent_pairs), doubles, sorted(rescue_depths),
            rejection_summary(rescue_pairs), sorted(rescue_triples))


def verify_remaining_mod128():
    states = {arms for arms in remaining_phase_shifts()
              if tuple(sorted(-arm.shift % 64 for arm in arms)) in AFTER_EARLY_FREEZES_MOD64}
    classes = {tuple(sorted(-arm.shift % 128 for arm in arms))
               for arms in pure_triple_extensions(states, 6)}
    rejected = {
        (65, 65, 77): (7, (2, 53, 33), 1, []),
        (33, 77, 97): (6, (1, 48, 24), 0, []),
        (13, 33, 33): (6, (0, 0, 0), 1, []),
        (33, 113, 125): (6, (1, 36, 16), 0, []),
        (49, 97, 125): (6, (1, 31, 22), 0, [16]),
        (33, 49, 61): (6, (1, 36, 14), 0, []),
    }
    assert rejected.keys() <= classes
    for residues, expected in rejected.items():
        assert verify_early_freezes(residues, 6) == (*expected, (0, 0, 0), [])
    remaining = classes - rejected.keys()
    assert remaining == MOD128_AFTER_EARLY_FREEZES
    print('Remaining sorted endpoint residues modulo 128:', sorted(remaining), flush=True)


def verify_mod128_class(residues, pure_depth, pair_summary, double_count,
                        rescue_summary, charged_pair_summary, triple_summary):
    states = {arms for arms in pure_triple_extensions(remaining_phase_shifts(), 6)
              if tuple(sorted(-arm.shift % 128 for arm in arms)) == residues}
    assert len(states) == 1
    pair_results = []
    doubles = 0
    rescue_depths = []
    charged_prefixes = set()
    empty_depth = None
    for position in range(7, pure_depth):
        if position >= 15:
            charged_prefixes.update((position, arms) for arms in charged_triple_extensions(states, position)
                                    if compatible_exponents(arms))
        next_states = set()
        for arms in sorted(pure_triple_extensions(states, position)):
            if not compatible_exponents(arms):
                continue
            frozen = sorted((arm for arm in arms if is_frozen(arm)),
                            key=lambda arm: (frozen_only_at_five(arm), arm))
            if not frozen:
                next_states.add(arms)
                continue
            if sum(not frozen_only_at_five(arm) for arm in frozen) >= 2:
                doubles += 1
                continue
            held = frozen[0]
            remaining = list(arms)
            remaining.remove(held)
            pair_results.append(pair_with_frozen_shift(held.shift, *remaining, position + 1, pair_summary[1]))
            if frozen_only_at_five(held):
                depth, cases = charged_rescues(held, *remaining, position + 1, 15, rescue_summary[1])
                rescue_depths.append(depth)
                charged_prefixes.update((charge_position, candidate) for charge_position, candidate in cases
                                        if compatible_exponents(candidate))
        states = next_states
        if not states:
            empty_depth = position + 1
            break
    check_summary((empty_depth, doubles), (pure_depth, double_count))
    check_summary(rejection_summary(pair_results), pair_summary)
    check_summary((len(rescue_depths), max(rescue_depths)), rescue_summary)
    if charged_pair_summary[0] is not None:
        assert len(charged_prefixes) == charged_pair_summary[0] + triple_summary[0]

    results_by_kind = {'pair': [], 'triple': []}
    for position, arms in sorted(charged_prefixes):
        kind, result = reject_prefix(arms, position + 1, charged_pair_summary[1], triple_summary[1])
        results_by_kind[kind].append(result)
    check_summary(rejection_summary(results_by_kind['pair']), charged_pair_summary)
    check_summary(rejection_summary(results_by_kind['triple']), triple_summary)
    print(f'Residues {residues} mod 128: rejected all branches.', flush=True)


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    for frozen, x, y, start, precision, peak in (
            (11, UNIT_ENDING, UNIT_ENDING, 4, 45, 68),
            (11, TWO_UNITS, THREE_UNITS, 4, 43, 46),
            (23, UNIT_ENDING, CHARGED_AT_FOUR, 5, 47, 42),
            (23, LOW_AT_FOUR, TWO_UNITS, 5, 47, 73),
            (47, CHARGED_AT_FIVE, FOUR_UNITS, 6, 22, 3)):
        assert pair_with_frozen_shift(frozen, x, y, start, precision) == (precision, peak)
        print(f'Frozen shift {frozen}, prefixes {x.shift}/{y.shift}: '
              f'rejected at {precision} bits (peak {peak:,} states).', flush=True)
    for charged, x, y, start, precision, peak in (
            (CHARGED_AT_THREE, UNIT_ENDING, UNIT_ENDING, 4, 148, 19192),
            (CHARGED_AT_THREE, TWO_UNITS, THREE_UNITS, 4, 129, 2908),
            (CHARGED_AT_FOUR, LOW_AT_FOUR, TWO_UNITS, 5, 142, 20445),
            (CHARGED_AT_FIVE, THREE_UNITS, FIVE_UNITS, 6, 86, 826),
            (CHARGED_AT_FIVE, TWO_UNITS, TWO_UNITS, 6, 164, 12568)):
        assert triple_with_fixed_charge(charged, x, y, start, precision) == (precision, peak)
        print(f'Charged prefix {charged.shift}, other prefixes {x.shift}/{y.shift}: '
              f'rejected at {precision} bits (peak {peak:,} states).', flush=True)
    # Each tuple records the number of cases, deepest rejection and peak states.
    for position, pair_summary, triple_summary in (
            (6, (5, 62, 45), (1, 42, 10)),
            (7, (7, 47, 29), (1, 142, 15238)),
            (8, (12, 45, 23), (1, 115, 2545)),
            (9, (14, 48, 33), (5, 135, 2805)),
            (10, (16, 53, 42), (3, 100, 1223))):
        verify_charge_position(position, pair_summary, triple_summary)
    verify_high_phase_25()
    verify_remaining_mod64()
    for position, pair_summary, triple_summary in (
            (11, (16, 51, 24), (7, 121, 2864)),
            (12, (22, 52, 32), (6, 136, 9872)),
            (13, (27, 57, 30), (11, 132, 3066)),
            (14, (68, 55, 31), (14, 123, 2247))):
        verify_charge_position(position, pair_summary, triple_summary, REMAINING_MOD64)
    assert verify_early_freezes((1, 33, 45)) == (
        8, (8, 61, 58), 2, [17, 18, 39], (23, 61, 35),
        [(15, 61, 154), (15, 115, 574), (19, 65, 219), (19, 99, 333), (21, 85, 202)],
    )
    assert verify_early_freezes((45, 49, 49)) == (7, (4, 63, 63), 1, [14, 19], (2, 34, 5), [])
    print('Residues (1,33,45) and (45,49,49) mod 64: rejected all branches.', flush=True)
    verify_remaining_mod128()
    verify_mod128_class((1, 1, 77), 54, (394, 96, 62), 118, (110, 72), (486, 82, 37), (130, 121, 1277))
    verify_mod128_class((1, 13, 65), 71, (3397, 102, 72), 876, (830, 91), (4100, 110, 83), (937, 131, 508))
    verify_mod128_class((13, 97, 97), 88, (7884, 122, 91), 2201, (1870, 104), (9914, 132, 107), (2229, 140, 1312))
    verify_mod128_class((61, 97, 113), 171, (None, 213, None), None,
                        (14166, 190), (None, 213, 120), (16471, 230, 4359))


if __name__ == '__main__':
    verify()
