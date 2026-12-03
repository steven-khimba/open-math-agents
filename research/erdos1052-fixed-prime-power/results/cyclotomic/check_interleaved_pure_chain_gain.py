"""Screen arbitrary pure-chain collections at fixed rational gains."""

from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache

from check_three_pure_ray_gains import passes_prime_screen, screened_prefixes
from check_two_pure_ray_gains import normalize_gain


def screened_starts(bits):
    limit = 1 << bits
    labels = []
    three_power = 1
    charge = 0
    while 2 * three_power <= limit:
        shift = 2 * three_power
        while shift <= limit:
            p = shift - 1
            if p >= 5 and passes_prime_screen(p):
                labels.append((p, charge))
            shift *= 2
        three_power *= 3
        charge += 1
    return sorted(labels)


def ceil_ratio(numerator, denominator):
    return (numerator + denominator - 1) // denominator


def start_excess(p, scale):
    for exponent in range(1, 21):
        first_parent = (p << exponent) - 1
        if first_parent % 3 == 1 and passes_prime_screen(first_parent):
            break
    else:
        first_parent = (p << 21) - 1
    return ceil_ratio(scale * (first_parent + 2*p + 1), p * (first_parent - 1))


@lru_cache(maxsize=131072)
def forced_skips(prefix, max_precision):
    steps = 0
    while prefix.bit_length() <= max_precision:
        successors = screened_prefixes(prefix)
        if len(successors) != 1:
            break
        prefix = successors[0]
        steps += 1
    return prefix, steps


def close_target(target, starts, bits, max_steps, max_precision, charge_limit=None,
                 compress_starts=False, target_skips=False, earliest_event=False,
                 gap=Fraction(0), one_sided=False, forbidden=(), required=(),
                 tight_margins=False):
    lower_target = target - gap
    upper_target = target if one_sided else target + gap
    assert 1 < lower_target <= upper_target
    scale = 1 << (bits + 24)
    if charge_limit is None:
        charge_limit = 0
        starts = [(p, 0) for p, _ in starts]
        far_tail = [ceil_ratio(scale * (14 + 8*bits), 1 << bits)]
    else:
        starts = [(p, cost) for p, cost in starts if cost <= charge_limit]
        far_tail = [ceil_ratio(scale * (4 + 2*charge), (1 << bits) - 2)
                    for charge in range(charge_limit + 1)]
    required_labels = {p for p, _ in required}
    fixed_charge = sum(cost for _, cost in required)
    assert len(required_labels) == len(required)
    assert not required_labels.intersection(forbidden) and fixed_charge <= charge_limit
    starts = [(p, cost) for p, cost in starts if p not in forbidden and p not in required_labels]
    remaining = [far_tail]
    for p, cost in reversed(starts):
        extra = start_excess(p, scale)
        following = remaining[-1]
        remaining.append([
            max(following[budget], following[budget - cost] + extra)
            if budget >= cost else following[budget]
            for budget in range(charge_limit + 1)
        ])
    remaining.reverse()

    # Each selected chain contributes (p+1) / lambda, with
    # lambda in (prefix/2^depth, (prefix+1)/2^depth].
    seen_start = None if compress_starts and not forbidden and not required else frozenset(forbidden) | required_labels
    prefixes = []
    numerator = low_product = high_product = 1
    for label, _ in required:
        prefix, steps = forced_skips(label - 1, max_precision)
        prefixes.append(prefix)
        numerator *= (label + 1) << steps
        low_product *= prefix
        high_product *= prefix + 1
    pending = [
        (0, charge_limit - fixed_charge, tuple(prefixes), seen_start, numerator, low_product, high_product),
    ]
    nodes = splits = max_stack = precision = margin_bits = 0
    while pending:
        index, budget, prefixes, seen, numerator, low_product, high_product = pending.pop()
        if compress_starts:
            while index < len(starts) and starts[index][1] > budget:
                index += 1
        nodes += 1
        if nodes > max_steps:
            return False, nodes, splits, max_stack, precision, margin_bits
        numerator_upper = numerator * upper_target.denominator
        deficit = high_product * upper_target.numerator - numerator_upper
        if deficit < 0:
            bound = high_product.bit_length()
            if tight_margins:
                bound -= (-deficit).bit_length() - 1
            margin_bits = max(margin_bits, bound)
            continue
        if target_skips and deficit:
            limit = (numerator_upper - 1) // deficit
            old_high_bits = high_product.bit_length()
            last_skipped = 0
            while index < len(starts) and starts[index][0] <= limit:
                last_skipped = starts[index][0]
                index += 1
            if prefixes and limit >= 2 * min(prefixes) + 1:
                updated_prefixes = list(prefixes)
                for axis, old in enumerate(prefixes):
                    steps = ((limit + 1) // (old + 1)).bit_length() - 1
                    if steps > 0:
                        high = (old + 1) << steps
                        new = high - 1
                        low_product = (low_product // old) * new
                        high_product <<= steps
                        numerator <<= steps
                        last_skipped = max(last_skipped, new)
                        updated_prefixes[axis] = new
                prefixes = tuple(updated_prefixes)
            if last_skipped:
                bound = old_high_bits + last_skipped.bit_length()
                if tight_margins:
                    strict_difference = numerator_upper - last_skipped * deficit
                    bound -= strict_difference.bit_length() - 1
                margin_bits = max(margin_bits, bound)
        remaining_scale = scale - remaining[index][budget]
        capped_numerator = numerator * lower_target.denominator * scale
        capped_denominator = low_product * lower_target.numerator * remaining_scale
        if capped_numerator < capped_denominator:
            bound = low_product.bit_length() + scale.bit_length()
            if tight_margins:
                strict_difference = capped_denominator - capped_numerator
                bound = (low_product.bit_length() + remaining_scale.bit_length()
                         - strict_difference.bit_length() + 1)
            margin_bits = max(margin_bits, bound)
            continue
        axis = min(range(len(prefixes)), key=prefixes.__getitem__) if prefixes else None
        if axis is not None:
            event_label = prefixes[axis]
            if earliest_event:
                # The marked child has mantissa prefix 2*v and prime 2*v+1.
                event_label = 2 * event_label + 1
        if index < len(starts) and (axis is None or starts[index][0] <= event_label):
            label, cost = starts[index]
            pending.append((index + 1, budget, prefixes, seen, numerator, low_product, high_product))
            if cost <= budget and (seen is None or label not in seen):
                prefix, steps = forced_skips(label - 1, max_precision)
                pending.append((
                    index + 1, budget - cost, (*prefixes, prefix), None if seen is None else seen | {label},
                    (numerator * (label + 1)) << steps, low_product * prefix, high_product * (prefix + 1),
                ))
        elif axis is not None:
            old = prefixes[axis]
            precision = max(precision, old.bit_length())
            if precision > max_precision:
                return False, nodes, splits, max_stack, precision, margin_bits
            splits += 1
            low_base, high_base = low_product // old, high_product // (old + 1)
            for new in screened_prefixes(old):
                if seen is not None and new % 2 == 0:
                    prime = new + 1
                    if prime in seen:
                        continue
                    updated = seen | {prime}
                else:
                    updated = seen
                new, steps = forced_skips(new, max_precision)
                updated_prefixes = (*prefixes[:axis], new, *prefixes[axis + 1:])
                pending.append((
                    index, budget, updated_prefixes, updated, numerator << (steps + 1),
                    low_base * new, high_base * (new + 1),
                ))
        else:
            return False, nodes, splits, max_stack, precision, margin_bits
        max_stack = max(max_stack, len(pending))
    denominator_bits = max(lower_target.denominator.bit_length(), upper_target.denominator.bit_length())
    return True, nodes, splits, max_stack, precision, margin_bits + denominator_bits


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--bits', type=int, default=64)
    parser.add_argument('--max-steps', type=int, default=3_000_000)
    parser.add_argument('--max-precision', type=int, default=64)
    parser.add_argument('--charge', type=int)
    parser.add_argument('--compress-starts', action='store_true')
    parser.add_argument('--target-skips', action='store_true')
    parser.add_argument('--earliest-event', action='store_true',
                        help='prioritize starts by the next possible mark label')
    parser.add_argument('--tight-margins', action='store_true',
                        help='use the exact pruning gaps to bound the separation radius')
    parser.add_argument('--gap-bits', type=int, help='certify a gain interval of radius 2^-BITS')
    parser.add_argument('--one-sided', action='store_true', help='certify the interval below the target')
    parser.add_argument('--forbid', type=int, nargs='+', default=(), help='unavailable ordinary labels')
    parser.add_argument('--require', nargs='+', default=(), metavar='PRIME:CHARGE',
                        help='mandatory chain roots with the charge already paid in their prefixes')
    parser.add_argument('--ratio', type=int, nargs=2, metavar=('NUMERATOR', 'DENOMINATOR'))
    parser.add_argument('--exponents', type=int, nargs='+', default=[*range(-19, 0), *range(1, 20)])
    args = parser.parse_args()
    assert args.bits >= 8
    assert args.charge is None or args.charge >= 0
    gap = Fraction(0) if args.gap_bits is None else Fraction(1, 1 << args.gap_bits)
    required = tuple(tuple(map(int, item.split(':'))) for item in args.require)
    targets = (
        [(str(Fraction(*args.ratio)), Fraction(*args.ratio))] if args.ratio
        else [(j, normalize_gain(Fraction(3)**j)) for j in args.exponents]
    )
    starts = screened_starts(args.bits)
    print('cutoff bits', args.bits, 'screened starts', len(starts), 'charge cap', args.charge, flush=True)
    if gap:
        print('gap bits', args.gap_bits, 'one-sided' if args.one_sided else 'two-sided', flush=True)
    if args.forbid:
        print('forbidden labels', sorted(set(args.forbid)), flush=True)
    if required:
        print('required roots and charges', required, flush=True)
    print('J  closed  nodes  ray-splits  stack  precision-bits  separation-bits', flush=True)
    excluded = []
    separation = nodes = 0
    for label, target in targets:
        closed, *statistics = close_target(
            target, starts, args.bits, args.max_steps, args.max_precision, args.charge,
            args.compress_starts, args.target_skips, args.earliest_event,
            gap, args.one_sided, args.forbid, required, args.tight_margins,
        )
        print(label, closed, *statistics, flush=True)
        if closed:
            excluded.append(label)
            nodes += statistics[0]
            separation = max(separation, statistics[-1])
    print('Excluded', excluded, 'from', len(targets), 'targets.')
    print('Closed nodes', nodes, 'common separation bits', separation)
