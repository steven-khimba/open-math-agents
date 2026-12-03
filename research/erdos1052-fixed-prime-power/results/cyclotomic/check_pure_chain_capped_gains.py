"""Exact capped-charge pure-chain sweep with gain envelopes and charged tail packing."""

from argparse import ArgumentParser
from bisect import bisect_left
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import prod

from check_three_pure_ray_gains import passes_prime_screen, screened_prefixes
from check_two_pure_ray_gains import is_prime, normalize_gain
from check_unrestricted_pure_chain_gain import (
    CUTOFF_EXPONENT,
    OpenBand,
    TAIL_EXPONENT,
    charged_choices,
    extra_start_choices,
    truncated_starts,
)


@lru_cache(maxsize=16384)
def first_gap_bound(prime):
    """Lower bound on the first upward pure gap, if the chain continues."""
    gap = 1 if prime % 3 == 1 else 2
    for _ in range(16):
        if passes_prime_screen((prime << gap) - 1):
            break
        gap += 2
    return gap


@lru_cache(maxsize=16384)
def upper_gain(prime):
    # Before the first possible mark at g, the mantissa exceeds p-2^(1-g).
    scale = 1 << (first_gap_bound(prime) - 1)
    return Fraction((prime + 1) * scale, prime * scale - 1)


def candidate_high_labels(cost, count, cutoff):
    """Each true label in order is at least the screened label of the same index."""
    value = 2 * 3**cost
    while value < 1 << cutoff:
        value *= 2
    labels = []
    for _ in range(80):
        if passes_prime_screen(value - 1):
            labels.append(value - 1)
            if len(labels) == count:
                return labels
        value *= 2
    while len(labels) < count:
        labels.append(value - 1)
        value *= 2
    return labels


@lru_cache(maxsize=None)
def tail_bound(unspent, cutoff=CUTOFF_EXPONENT):
    neutral = sum(
        (Fraction(2, (1 << exponent) - 2)
         for exponent in range(cutoff + 1, TAIL_EXPONENT)
         if is_prime(exponent) and passes_prime_screen((1 << exponent) - 1)),
        Fraction(8, 1 << TAIL_EXPONENT),
    )
    best = [Fraction(1)] * (unspent + 1)
    for cost in range(1, unspent + 1):
        choices = [Fraction(1)]
        for label in candidate_high_labels(cost, unspent // cost, cutoff):
            choices.append(choices[-1] * (1 + Fraction(3, 2 * label - 1)))
        best = [
            max(best[budget - count * cost] * factor
                for count, factor in enumerate(choices) if count * cost <= budget)
            for budget in range(unspent + 1)
        ]
    return best[unspent] / (1 - neutral)


@lru_cache(maxsize=131072)
def next_branches(prefix):
    """Compress forced unmarked digits, then split at the first open decision."""
    steps = 0
    while steps < 24:
        options = screened_prefixes(prefix)
        if len(options) == 2:
            return tuple((value, steps + 1) for value in options)
        prefix = options[0]
        steps += 1
    return ((prefix, steps),)


def capped_sweep(starts, lower, upper):
    """Use compulsory zero-free intervals, forced runs, and relative-width splits."""
    depths = tuple(first_gap_bound(prime) - 1 for prime in starts)
    prefixes = tuple((prime << depth) - 1 for prime, depth in zip(starts, depths))
    starting_bits = tuple((prime - 1).bit_length() for prime in starts)
    pending = [(prefixes, prod(prefixes), prod(value + 1 for value in prefixes),
                sum(depths))]
    widest = 1
    deepest = max(depths)
    steps = 0
    while pending:
        prefixes, low_product, high_product, total_depth = pending.pop()
        if low_product * upper.denominator >= (upper.numerator << total_depth):
            continue
        if high_product * lower.denominator < (lower.numerator << total_depth):
            continue

        axis = min(range(len(prefixes)), key=prefixes.__getitem__)
        old = prefixes[axis]
        steps += 1
        if steps > 4_000_000 or old.bit_length() > 84:
            raise OpenBand((starts, "unresolved capped band", steps, deepest))

        low_base = low_product // old
        high_base = high_product // (old + 1)
        for new, shift in next_branches(old):
            deepest = max(deepest, new.bit_length() - starting_bits[axis])
            coords = (*prefixes[:axis], new, *prefixes[axis + 1:])
            pending.append((coords, low_base * new, high_base * (new + 1),
                            total_depth + shift))
        widest = max(widest, len(pending))
    return deepest, widest


@lru_cache(maxsize=16384)
def gain_envelope(starts):
    numerator = prod(prime + 1 for prime in starts)
    minimum = Fraction(numerator, prod(starts))
    maximum = prod(upper_gain(prime) for prime in starts)
    return numerator, minimum, maximum


def merge_intervals(intervals):
    merged = []
    for lower, upper in sorted(intervals):
        if not merged or lower > merged[-1][1]:
            merged.append((lower, upper))
        else:
            last_lower, last_upper = merged[-1]
            merged[-1] = (last_lower, max(last_upper, upper))
    return tuple(merged)


@lru_cache(maxsize=1024)
def coordinate_envelope(prime, bits):
    depth = max(0, bits - (prime - 1).bit_length())
    start_depth = min(depth, first_gap_bound(prime) - 1)
    prefixes = [(prime << start_depth) - 1]
    for _ in range(start_depth, depth):
        prefixes = [new for prefix in prefixes for new in screened_prefixes(prefix)]
        if len(prefixes) > 16000:
            return None
    return depth, depth, merge_intervals((prefix, prefix + 1) for prefix in prefixes)


@lru_cache(maxsize=384)
def interval_envelope(starts, bits):
    if not starts:
        return 0, 0, ((1, 1),)
    prefix = interval_envelope(starts[:-1], bits)
    last = coordinate_envelope(starts[-1], bits)
    if prefix is None or last is None:
        return None
    shift, depth, intervals = prefix
    extra_shift, extra_depth, extra_intervals = last
    if len(intervals) * len(extra_intervals) > 200000:
        return None
    multiplied = merge_intervals(
        (low * extra_low, high * extra_high)
        for low, high in intervals for extra_low, extra_high in extra_intervals
    )
    return shift + extra_shift, max(depth, extra_depth), multiplied


def envelope_exclusion(starts, lower, upper):
    neutral = tuple(sorted(prime for prime in starts if prime % 3 == 1))
    charged = tuple(sorted(prime for prime in starts if prime % 3 != 1))
    for bits in (19, 25, 30):
        first = interval_envelope(neutral, bits)
        second = interval_envelope(charged, bits)
        if first is None or second is None:
            break
        shift, depth, intervals = first
        extra_shift, extra_depth, extra_intervals = second
        ends = tuple(high for _, high in extra_intervals)
        scaled_lower = lower.numerator << (shift + extra_shift)
        scaled_upper = upper.numerator << (shift + extra_shift)
        for low, high in intervals:
            # Even touching endpoints are retained by this envelope test.
            minimum_high = (scaled_lower + high * lower.denominator - 1) // (high * lower.denominator)
            index = bisect_left(ends, minimum_high)
            if index < len(ends) and low * extra_intervals[index][0] * upper.denominator <= scaled_upper:
                break
        else:
            return max(depth, extra_depth), 0
    return None


def checked_sweep(starts, lower, upper, prefilter):
    if prefilter:
        result = envelope_exclusion(starts, lower, upper)
        if result is not None:
            return result
    return capped_sweep(starts, lower, upper)


def refine_band(starts, gain, unspent, cutoff, prefilter):
    count = deepest = widest = 0
    for extra, remaining in extra_start_choices(unspent, cutoff):
        extended = (*starts, *extra)
        numerator, minimum, maximum = gain_envelope(extended)
        tail = tail_bound(remaining, cutoff)
        if minimum > gain or maximum * tail < gain:
            continue
        target = Fraction(numerator) / gain
        depth, width = checked_sweep(extended, target, target * tail, prefilter)
        count += 1
        deepest = max(deepest, depth)
        widest = max(widest, width)
    return count, deepest, widest


def exclude_target(gain, charge, refinement, prefilter=False):
    neutral = [prime for prime in truncated_starts(0) if Fraction(prime + 1, prime) <= gain]
    charged = [
        (starts, used, *gain_envelope(starts))
        for starts, used in charged_choices(charge)
        if Fraction(prod(prime + 1 for prime in starts), prod(starts)) <= gain
    ]
    count = deepest = widest = 0
    for size in range(len(neutral) + 1):
        for subset in combinations(neutral, size):
            neutral_numerator, neutral_minimum, neutral_maximum = gain_envelope(subset)
            for extra, used, charged_numerator, charged_minimum, charged_maximum in charged:
                tail = tail_bound(charge - used)
                if neutral_minimum * charged_minimum > gain:
                    continue
                if neutral_maximum * charged_maximum * tail < gain:
                    continue
                starts = (*subset, *extra)
                assert starts, "unselected high starts alone not excluded"
                target = Fraction(neutral_numerator * charged_numerator) / gain
                try:
                    depth, width = checked_sweep(starts, target, target * tail, prefilter)
                    cases = 1
                except OpenBand:
                    if refinement is None:
                        raise
                    cases, depth, width = refine_band(starts, gain, charge - used, refinement, prefilter)
                count += cases
                deepest = max(deepest, depth)
                widest = max(widest, width)
    return count, deepest, widest


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--charge", type=int, default=4)
    parser.add_argument("--exponents", nargs="+", type=int, default=[*range(-19, 0), *range(1, 20)])
    parser.add_argument("--refinement-cutoff", type=int, default=61)
    parser.add_argument("--prefilter", action="store_true")
    args = parser.parse_args()
    assert args.charge >= 0
    assert CUTOFF_EXPONENT < args.refinement_cutoff < TAIL_EXPONENT
    print(f"charge {args.charge}; cutoff 2^{CUTOFF_EXPONENT}-1; refinement {args.refinement_cutoff}")
    print("J  bounded-start subsets  depth  stack-width")
    total = deepest = widest = 0
    for exponent in args.exponents:
        gain = normalize_gain(Fraction(3)**exponent)
        result = exclude_target(gain, args.charge, args.refinement_cutoff, args.prefilter)
        print(exponent, *result)
        total += result[0]
        deepest = max(deepest, result[1])
        widest = max(widest, result[2])
    print("totals/maxima", total, deepest, widest)


if __name__ == "__main__":
    main()
