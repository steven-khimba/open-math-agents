"""Replay exact outside-column and binary-layer matching in the fixed-z branch."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
from runpy import run_path
from typing import NamedTuple


DIRECTORY = Path(__file__).parent
THREE = run_path(str(DIRECTORY / 'erdos1052-six-candidate-three-cuts.py'))
LAYER = run_path(str(DIRECTORY / 'erdos1052-six-candidate-layer-budget.py'))
R, Z = LAYER['R'], LAYER['Z']
ERROR = Fraction(1, 2**800)
BIN_BITS = 15
CUTOFF = 140
EXPECTED = {
    (15391, False): 82,
    (15391, True): 93,
    (15619, True): 79,
    (16651, True): 129,
    (17029, True): None,
    (17839, True): 108,
    (18121, True): None,
}


class Package(NamedTuple):
    mask: int
    lower: Fraction
    upper_without_tail: Fraction
    dyadic_floor: int
    required: tuple[int, ...]


class Cut(NamedTuple):
    first: int
    second: int
    mask: int
    tail: Fraction


class Match(NamedTuple):
    total: int
    outside: tuple[int, int, int]
    binary: tuple[int, int, int]
    cross: tuple[tuple[int, int], ...]
    masks: tuple[int, int, int, int]


def valuation(value, prime):
    return THREE['valuation'](value, prime)


@cache
def first_parent_floor(top, w, has_63463):
    if top == 63463:
        return 2_161_422_853

    # An unprescribed additional simple child is at least 223. The known
    # suppliers of smaller possible children cannot also supply this top.
    for child in (3, 5, 7, 19, 31):
        parent = LAYER['SUPPLIERS']['FORCED_PARENT'][child]
        assert (parent + 1) % top != 0
    candidates = [446 * top - 1]
    for exponent in range(1, 9):
        parent = (top << exponent) - 1
        if parent % 3 != 1 or parent in (R, Z, w):
            continue
        if has_63463 is False and parent == 63463:
            continue
        if all(parent % divisor for divisor in range(5, isqrt(parent) + 1, 2)):
            candidates.append(parent)
    return min(candidates)


def packages(w, source, targets, groups, has_63463):
    for mask in range(1 << len(groups)):
        selected = [group for bit, group in enumerate(groups) if mask >> bit & 1]
        primes = sum(selected, ())
        lower = prod((Fraction(p + 1, p) for p in primes), start=Fraction(1))
        paths = prod(Fraction(q + 1, q - 1) for q in (
            first_parent_floor(group[-1], w, has_63463) for group in selected
        ))
        dyadic_floor = (
            sum(THREE['COST'](p) for p in primes) + (63463 in primes)
            + (12 if source == R else int(source != 2))
        )
        if source == R:
            lower *= Fraction(32, 31)
        required = tuple(sum(valuation(p + 1, target) for p in primes) for target in targets)
        yield Package(mask, lower, lower * paths * (1 + ERROR), dyadic_floor, required)


def interval_bins(rows, cap, error=0):
    bins = defaultdict(list)
    for row in rows:
        lower = row.lower / (1 + error)
        upper = row.upper_without_tail * cap
        first = (lower.numerator << BIN_BITS) // lower.denominator
        last = (upper.numerator << BIN_BITS) // upper.denominator
        data = (lower.numerator, lower.denominator, upper.numerator, upper.denominator, row)
        for index in range(first, last + 1):
            bins[index].append(data)
    return bins


def compatible_packages(numerator, denominator, bins):
    index = (numerator << BIN_BITS) // denominator
    for lower_n, lower_d, upper_n, upper_d, row in bins.get(index, ()):
        if lower_n * denominator <= numerator * lower_d and numerator * upper_d <= upper_n * denominator:
            yield row


def powers_below(base, limit):
    value = 1
    while value < limit:
        yield value
        value *= base


def repeated_cuts(source, targets, max_deficit, min_deficit, rows, cap):
    bins = interval_bins(rows, cap)
    by_deficit = defaultdict(list)
    for deficit in range(min_deficit, max_deficit + 1):
        denominator = source**deficit
        for first, power_first in enumerate(powers_below(targets[0], denominator)):
            limit = (denominator + power_first - 1) // power_first
            for second, power_second in enumerate(powers_below(targets[1], limit)):
                odd = power_first * power_second
                dyadic_cost = max(1, denominator.bit_length() - odd.bit_length())
                if odd << dyadic_cost <= denominator:
                    dyadic_cost += 1
                numerator = odd << dyadic_cost
                for row in compatible_packages(numerator, denominator, bins):
                    if dyadic_cost < row.dyadic_floor or first < row.required[0] or second < row.required[1]:
                        continue
                    need = max(Fraction(1), Fraction(numerator, denominator) / row.upper_without_tail)
                    by_deficit[deficit].append(Cut(first, second, row.mask, need))
    return by_deficit


def binary_layer_matches(rows, cap, powers, cutoff):
    bins = interval_bins(rows, cap, ERROR)
    by_mask = defaultdict(list)
    exact = {}
    power_r, power_z, power_w = powers
    for r in range(cutoff + 1):
        for z in range(cutoff - r + 1):
            for w in range(cutoff - r - z + 1):
                copies = r + z + w
                if not copies:
                    continue
                transfer = power_r[r] * power_z[z] * power_w[w]
                denominator = 1 << (transfer.bit_length() - 1)
                for row in compatible_packages(transfer, denominator, bins):
                    need_r, need_z, need_w = row.required
                    if r < need_r or z < need_z or w < need_w:
                        continue
                    need = max(Fraction(1), Fraction(transfer, denominator) / row.upper_without_tail)
                    by_mask[row.mask].append((copies, r, z, w, need))
                    exact[row.mask, r, z, w] = need
    for options in by_mask.values():
        options.sort()

    @cache
    def allocate(parts, mask, r, z, w, initial):
        if parts == 1:
            return exact.get((mask, r, z, w)) if z or not initial else None
        best = None
        submask = mask
        while True:
            for copies, part_r, part_z, part_w, need in by_mask[submask]:
                if copies > r + z + w - parts + 1:
                    break
                if part_r > r or part_z > z or part_w > w or (initial and not part_z):
                    continue
                rest = allocate(parts - 1, mask ^ submask, r - part_r, z - part_z, w - part_w, False)
                if rest is not None:
                    combined = need * rest
                    if combined <= cap and (best is None or combined < best):
                        best = combined
            if not submask:
                break
            submask = (submask - 1) & mask
        return best

    return allocate


def match_at_total(total, cuts, binary, allocate, binary_layers, powers, cap, min_pair, min_binary):
    cuts_r, cuts_z, cuts_w = cuts
    all_mask = len(binary) - 1
    power_r, power_z, power_w = powers
    for outside_z, at_z in cuts_z.items():
        for outside_w, at_w in cuts_w.items():
            if outside_z + outside_w < min_pair:
                continue
            outside_r = total - outside_z - outside_w
            at_r = cuts_r.get(outside_r, ())
            if not at_r:
                continue
            for zr, zw, mask_z, tail_z in at_z:
                if zr > outside_r or zw > outside_w:
                    continue
                for wr, wz, mask_w, tail_w in at_w:
                    tail_zw = tail_z * tail_w
                    if mask_z & mask_w or zr + wr > outside_r or wz >= outside_z or tail_zw > cap:
                        continue
                    bin_r = outside_r - zr - wr
                    for rz, rw, mask_r, tail_r in at_r:
                        if mask_r & (mask_z | mask_w) or wz + rz >= outside_z or zw + rw > outside_w:
                            continue
                        bin_z = outside_z - wz - rz
                        bin_w = outside_w - zw - rw
                        if bin_r + bin_z + bin_w < min_binary:
                            continue
                        mask_binary = all_mask ^ (mask_r | mask_z | mask_w)
                        row = binary[mask_binary]
                        need_r, need_z, need_w = row.required
                        if bin_r < need_r or bin_z < need_z or bin_w < need_w:
                            continue
                        transfer = power_r[bin_r] * power_z[bin_z] * power_w[bin_w]
                        mantissa = Fraction(transfer, 1 << (transfer.bit_length() - 1))
                        if mantissa < row.lower or mantissa > row.upper_without_tail * cap:
                            continue
                        repeated_tail = tail_r * tail_zw
                        if max(Fraction(1), mantissa / row.upper_without_tail) * repeated_tail > cap:
                            continue
                        if binary_layers > 1:
                            binary_tail = allocate(binary_layers, mask_binary, bin_r, bin_z, bin_w, True)
                            if binary_tail is None or binary_tail * repeated_tail > cap:
                                continue
                        return Match(total, (outside_r, outside_z, outside_w), (bin_r, bin_z, bin_w),
                                     ((rz, rw), (zr, zw), (wr, wz)), (mask_binary, mask_r, mask_z, mask_w))
    return None


def forced_groups(w, has_63463):
    groups = THREE['known_groups'](w)
    if w == 15391 and has_63463:
        return [(7933, 63463) if group == (7933,) else group for group in groups]
    if w == 15391:
        return [(30781, 61561) if group == (30781,) else group for group in groups]
    return groups


def terminal_cap(w, groups):
    all_primes = sum(groups, ())
    assert len(set(all_primes)) == len(all_primes)
    assert all(
        terminal + 1 == (1 << THREE['COST'](terminal)) * prod(
            base**valuation(terminal + 1, base) for base in (R, Z, w)
        )
        for terminal, *_ in groups
    )
    assert all((p + 1) % q == 0 for group in groups for q, p in zip(group, group[1:]))
    large_terminals = [group[0] for group in groups if group[0] > LAYER['TERMINAL_CUTOFF']]
    assert all(terminal <= LAYER['PRIME_TEST_LIMIT'] and terminal % 3 == 1 for terminal in large_terminals)
    assert all(valuation(terminal + 1, q) <= 6 for terminal in large_terminals for q in (R, Z, w))
    assert set(large_terminals) == set(LAYER['CERTIFY_PRIMES'](large_terminals))
    removed_tail = sum(Fraction(2, terminal + 1) for terminal in large_terminals)
    return 1 / (1 - LAYER['terminal_tail'](w) + removed_tail)


def first_match(w, has_63463, binary_layers, cutoff=CUTOFF):
    groups = forced_groups(w, has_63463)
    cap = terminal_cap(w, groups)
    assert 2 * Z**cutoff < 2**4096 < 2**(2**23 - 2)
    assert min(R**67, Z**128, w**512) > ERROR.denominator
    min_r, min_total = THREE['EXPECTED'][w]
    min_z, min_w, min_pair = THREE['PAIR']['EXPECTED'][w]
    min_binary = THREE['BINARY']['EXPECTED'][w][0] + 1
    setup = ((R, (Z, w), cutoff - min_pair, min_r),
             (Z, (R, w), cutoff - min_r - min_w, min_z),
             (w, (R, Z), cutoff - min_r - min_z, min_w))
    cuts = tuple(repeated_cuts(source, targets, max_j, min_j, packages(w, source, targets, groups, has_63463), cap)
                 for source, targets, max_j, min_j in setup)
    binary = {row.mask: row for row in packages(w, 2, (R, Z, w), groups, has_63463)}
    powers = tuple(tuple(base**e for e in range(cutoff + 1)) for base in (R, Z, w))
    allocate = binary_layer_matches(binary.values(), cap, powers, cutoff) if binary_layers > 1 else None
    for total in range(min_total, cutoff + 1):
        answer = match_at_total(total, cuts, binary, allocate, binary_layers, powers, cap, min_pair, min_binary)
        if answer is not None:
            return answer
    return None



def verify_strict_witness(result):
    w = 15391
    groups = forced_groups(w, False)
    cap = terminal_cap(w, groups)
    assert result == Match(82, (30, 33, 19), (0, 22, 12), ((6, 3), (23, 4), (7, 5)), (0, 8, 19, 4))
    root_tail = Fraction(1)
    root_product = Fraction(1)
    for source, targets, outside, cross, mask in zip(
        (R, Z, w), ((Z, w), (R, w), (R, Z)), result.outside, result.cross, result.masks[1:], strict=True
    ):
        row = next(row for row in packages(w, source, targets, groups, False) if row.mask == mask)
        odd = prod(base**e for base, e in zip(targets, cross, strict=True))
        denominator = source**outside
        cost = max(1, denominator.bit_length() - odd.bit_length())
        if odd << cost <= denominator:
            cost += 1
        ratio = Fraction(odd << cost, denominator)
        assert row.lower < ratio < 2
        root_product *= ratio
        root_tail *= max(Fraction(1), ratio * (1 + ERROR) / row.upper_without_tail)
    half_transfer = Z**11 * w**6
    mantissa = Fraction(half_transfer, 1 << (half_transfer.bit_length() - 1))
    assert 1 < mantissa < 2 and 1 < mantissa**2 < 2
    assert root_product * mantissa**2 == 2
    assert root_tail * mantissa**2 + Fraction(1, 2**40) < cap
    print('The strict 15391 witness extends to an unbounded family in the matching relaxation.', flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimisation.')
    for (candidate, has_prime), expected in EXPECTED.items():
        result = first_match(candidate, has_prime, 2)
        assert (result.total if result else None) == expected, (candidate, has_prime, result)
        print(f'{candidate} (63463={has_prime}): {result if result else f"no match through {CUTOFF}"}', flush=True)
        if (candidate, has_prime) == (15391, False):
            verify_strict_witness(result)
