"""Exact dyadic gain screen for unary forests with bounded charged edges."""

from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache

from check_interleaved_pure_chain_gain import ceil_ratio, screened_starts, start_excess
from check_three_pure_ray_gains import passes_prime_screen, screened_prefixes


@lru_cache(maxsize=131072)
def next_options(prefix, charge_budget):
    options = [(2 * prefix + 1, 0, 2, 0)]
    neutral = screened_prefixes(prefix)
    if len(neutral) == 2:
        options.append((2 * prefix, 0, 2, 2 * prefix + 1))

    factor = 2
    for charge in range(1, charge_budget + 1):
        factor *= 3
        parent = factor * (prefix + 1) - 1
        if passes_prime_screen(parent):
            options.append((parent - 1, charge, factor, parent))
    return options


@lru_cache(maxsize=131072)
def forced_skips(prefix, charge_budget, precision):
    steps = 0
    while prefix.bit_length() <= precision:
        options = next_options(prefix, charge_budget)
        if len(options) > 1:
            break
        prefix = options[0][0]
        steps += 1
    return prefix, steps


def pending_caps(starts, charge, bits, scale, slots):
    far = [ceil_ratio(scale * (4 + 2 * budget), (1 << bits) - 2)
           for budget in range(charge + 1)]
    caps = [far]
    for label, cost in reversed(starts):
        if not slots:
            increment = start_excess(label, scale)
        elif label % 3 == 2:
            increment = ceil_ratio(3 * scale, 2 * label - 1)
        else:
            increment = ceil_ratio(2 * scale, label - 1)
        following = caps[-1]
        caps.append([
            max(following[budget], following[budget - cost] + increment)
            if cost <= budget else following[budget]
            for budget in range(charge + 1)
        ])
    return tuple(reversed(caps))


def check(lower, upper, bits, precision, max_steps, charge, slots, forbidden, required):
    unavailable = set(forbidden)
    roots = {p for p, _ in required}
    assert len(roots) == len(required) and not roots & unavailable
    remaining = charge - sum(cost for _, cost in required)
    assert remaining >= 0
    starts = [(p, cost) for p, cost in screened_starts(bits)
              if cost <= remaining and p not in unavailable and p not in roots]
    scale = 1 << (bits + 24)
    caps = tuple(pending_caps(starts, remaining, bits, scale, may_charge)
                 for may_charge in range(2))

    prefixes = []
    numerator = low_product = high_product = 1
    for label, _ in required:
        prefix, skips = forced_skips(label - 1, remaining if slots else 0, precision)
        prefixes.append(prefix)
        numerator *= (label + 1) << skips
        low_product *= prefix
        high_product *= prefix + 1
    pending = [(0, remaining, slots, tuple(prefixes), numerator, low_product, high_product)]
    nodes = splits = widest = deepest = 0

    while pending:
        index, budget, slots, prefixes, numerator, low_product, high_product = pending.pop()
        nodes += 1
        if nodes > max_steps:
            return False, nodes, splits, widest, deepest
        upper_product = numerator * upper.denominator
        deficit = high_product * upper.numerator - upper_product
        if deficit < 0:
            continue
        limit = (upper_product - 1) // deficit if deficit > 0 else None
        while index < len(starts):
            p, cost = starts[index]
            if cost <= budget and (limit is None or p > limit):
                break
            index += 1

        if numerator * lower.denominator * scale < (
            low_product * lower.numerator * (scale - caps[bool(slots)][index][budget])
        ):
            continue

        axis = min(range(len(prefixes)), key=prefixes.__getitem__) if prefixes else None
        if index < len(starts) and (axis is None or starts[index][0] <= 2 * prefixes[axis] + 1):
            label, cost = starts[index]
            pending.append((index + 1, budget, slots, prefixes, numerator, low_product, high_product))
            next_budget = budget - cost
            prefix, skips = forced_skips(label - 1, next_budget if slots else 0, precision)
            pending.append((
                index + 1, next_budget, slots, (*prefixes, prefix),
                numerator * ((label + 1) << skips),
                low_product * prefix, high_product * (prefix + 1),
            ))
        elif axis is not None:
            prefix = prefixes[axis]
            deepest = max(deepest, prefix.bit_length())
            if deepest > precision:
                return False, nodes, splits, widest, deepest

            # Move directly to the first dyadic level whose largest possible
            # charged mark might clear the target threshold. No neutral mark
            # can clear it when neither can even the largest charged mark.
            skipped = 0
            active_budget = budget if slots else 0
            if limit is not None:
                maximum_multiplier = 3**active_budget
                ratio = (limit + 1) // (maximum_multiplier * (prefix + 1))
                skipped = max(0, ratio.bit_length() - 1)
            if skipped:
                old = prefix
                prefix = ((old + 1) << skipped) - 1
                numerator <<= skipped
                low_product = low_product // old * prefix
                high_product <<= skipped

            low_base = low_product // prefix
            high_base = high_product // (prefix + 1)
            splits += 1
            for successor, cost, factor, label in next_options(prefix, active_budget):
                if label and (label in unavailable or label in roots or (limit is not None and label <= limit)):
                    continue
                new_budget = budget - cost
                new_slots = slots - (1 if cost else 0)
                successor, steps = forced_skips(successor, new_budget if new_slots else 0, precision)
                coordinates = (*prefixes[:axis], successor, *prefixes[axis + 1:])
                pending.append((
                    index, new_budget, new_slots, coordinates, numerator * (factor << steps),
                    low_base * successor, high_base * (successor + 1),
                ))
        else:
            return False, nodes, splits, widest, deepest
        widest = max(widest, len(pending))

    return True, nodes, splits, widest, deepest


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--ratio", nargs=2, type=int, required=True)
    parser.add_argument("--charge", type=int, required=True)
    parser.add_argument("--charged-edges", type=int, required=True)
    parser.add_argument("--gap-bits", type=int)
    parser.add_argument("--bits", type=int, default=95)
    parser.add_argument("--precision", type=int, default=95)
    parser.add_argument("--max-steps", type=int, default=5_000_000)
    parser.add_argument("--forbid", nargs="+", type=int, default=())
    parser.add_argument("--require", nargs="+", default=())
    args = parser.parse_args()
    target = Fraction(*args.ratio)
    gap = Fraction(1, 1 << args.gap_bits) if args.gap_bits is not None else Fraction()
    assert 1 < target - gap <= target < 2
    required = tuple(tuple(map(int, item.split(":"))) for item in args.require)
    print("Target", target, "one-sided gap bits", args.gap_bits, "charge cap", args.charge,
          "charged edges cap", args.charged_edges, flush=True)
    print("Required", required, "forbidden", sorted(args.forbid), flush=True)
    print("Closed, nodes, splits, stack, precision", check(
        target - gap, target, args.bits, args.precision, args.max_steps, args.charge,
        args.charged_edges, args.forbid, required), flush=True)
