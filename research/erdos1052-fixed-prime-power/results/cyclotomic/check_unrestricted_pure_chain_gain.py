"""Exact gain exclusion of arbitrary numbers of pure 3-core chains of charge at most one."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations, product
from math import prod

from check_three_pure_ray_gains import passes_prime_screen, screened_prefixes
from check_two_pure_ray_gains import is_prime, normalize_gain

CUTOFF_EXPONENT = 31
TAIL_EXPONENT = 96


def truncated_starts(charge):
    limit = (1 << CUTOFF_EXPONENT) - 1
    starts = []
    power = 2 * 3**charge
    while power - 1 <= limit:
        prime = power - 1
        if prime >= 5 and is_prime(prime):
            starts.append(prime)
        power *= 2
    return starts


def first_eligible_large_start(charge, cutoff_exponent):
    power = 2 * 3**charge
    while power < (1 << cutoff_exponent):
        power *= 2
    for _ in range(80):
        if passes_prime_screen(power - 1):
            break
        power *= 2
    return power - 1


def tail_bound(unspent, sieve_tail=False, cutoff_exponent=CUTOFF_EXPONENT):
    neutral = sum(
        (Fraction(2, (1 << exponent) - 2)
         for exponent in range(cutoff_exponent + 1, TAIL_EXPONENT)
         if is_prime(exponent)
         and (not sieve_tail or passes_prime_screen((1 << exponent) - 1))),
        Fraction(),
    )
    neutral += Fraction(8, 1 << TAIL_EXPONENT)
    if sieve_tail and unspent:
        per_unit = max(Fraction(2, cost * (first_eligible_large_start(cost, cutoff_exponent) - 1))
                       for cost in range(1, unspent + 1))
        charged = unspent * per_unit
    else:
        charged = Fraction(2 * unspent, (1 << cutoff_exponent) - 2)
    return 1 / (1 - neutral - charged)


class OpenBand(AssertionError):
    pass


def closed_sweep(starts, lower, upper):
    """Sweep (lower cell endpoint, upper cell endpoint] in each coordinate."""
    layer = [(tuple(prime - 1 for prime in starts), frozenset(starts))]
    widest = 1
    for depth in range(1, 56):
        scale = 1 << (len(starts) * depth)
        scaled_lower = lower.numerator * scale
        scaled_upper = upper.numerator * scale
        next_layer = []
        for prefixes, seen in layer:
            for floors in product(*(screened_prefixes(value) for value in prefixes)):
                if prod(floors) * upper.denominator >= scaled_upper:
                    continue
                if prod(value + 1 for value in floors) * lower.denominator < scaled_lower:
                    continue
                marked = [value + 1 for value in floors if value % 2 == 0]
                if len(marked) != len(set(marked)) or any(prime in seen for prime in marked):
                    continue
                next_layer.append((floors, seen.union(marked)))
                if len(next_layer) > 20000:
                    raise OpenBand((starts, lower, upper, "unresolved chain width"))
        if not next_layer:
            return depth, widest
        widest = max(widest, len(next_layer))
        layer = next_layer
    raise OpenBand((starts, lower, upper, "unresolved chain band"))


def adaptive_sweep(starts, lower, upper):
    """Split the coordinate with largest relative width, in a depth-first sweep."""
    prefixes = tuple(prime - 1 for prime in starts)
    initial_bits = tuple(value.bit_length() for value in prefixes)
    pending = [(prefixes, prod(prefixes), prod(starts), 0, frozenset(starts))]
    widest = 1
    deepest = steps = 0
    while pending:
        prefixes, low_product, high_product, total_depth, seen = pending.pop()
        if low_product * upper.denominator >= (upper.numerator << total_depth):
            continue
        if high_product * lower.denominator < (lower.numerator << total_depth):
            continue

        axis = min(range(len(prefixes)), key=prefixes.__getitem__)
        old = prefixes[axis]
        steps += 1
        deepest = max(deepest, old.bit_length() - initial_bits[axis] + 1)
        if steps > 4_000_000 or old.bit_length() > 75:
            raise OpenBand((starts, lower, upper, "unresolved adaptive band"))

        low_base = low_product // old
        high_base = high_product // (old + 1)
        for new in screened_prefixes(old):
            if new % 2 == 0:
                prime = new + 1
                if prime in seen:
                    continue
                updated = seen.union((prime,))
            else:
                updated = seen
            coords = (*prefixes[:axis], new, *prefixes[axis + 1:])
            pending.append((coords, low_base * new, high_base * (new + 1),
                            total_depth + 1, updated))
        widest = max(widest, len(pending))
    return deepest, widest


def charged_choices(charge):
    pool = [(prime, cost) for cost in range(1, charge + 1)
            for prime in truncated_starts(cost)]

    def choices(index, remaining, starts):
        yield starts, charge - remaining
        for position in range(index, len(pool)):
            prime, cost = pool[position]
            if cost <= remaining:
                yield from choices(position + 1, remaining - cost, (*starts, prime))
    return list(choices(0, charge, ()))


def extra_start_choices(unspent, cutoff_exponent):
    pool = []
    limit = (1 << cutoff_exponent) - 1
    old_limit = (1 << CUTOFF_EXPONENT) - 1
    for cost in range(unspent + 1):
        power = 2 * 3**cost
        exponent = 1
        while power - 1 <= limit:
            if (power - 1 > old_limit and (cost > 0 or is_prime(exponent))
                    and passes_prime_screen(power - 1)):
                pool.append((power - 1, cost))
            power *= 2
            exponent += 1

    def choices(index, remaining, starts):
        yield starts, remaining
        for position in range(index, len(pool)):
            prime, cost = pool[position]
            if cost <= remaining:
                yield from choices(position + 1, remaining - cost, (*starts, prime))
    return choices(0, unspent, ())


def refine_band(starts, gain, unspent, cutoff_exponent, sweep):
    count = deepest = widest = 0
    for extra, remaining in extra_start_choices(unspent, cutoff_exponent):
        extended = (*starts, *extra)
        numerator = prod(prime + 1 for prime in extended)
        tail = tail_bound(remaining, True, cutoff_exponent)
        minimum = Fraction(numerator, prod(extended))
        maximum = Fraction(numerator, prod(prime - 1 for prime in extended))
        if minimum > gain or maximum * tail < gain:
            continue
        target = Fraction(numerator) / gain
        depth, width = sweep(extended, target, target * tail)
        count += 1
        deepest = max(deepest, depth)
        widest = max(widest, width)
    return count, deepest, widest


def exclude_target(gain, charge, sieve_tail=False, refinement=None, sweep=closed_sweep):
    neutral = truncated_starts(0)
    charged = charged_choices(charge)
    count = deepest = widest = 0
    for size in range(len(neutral) + 1):
        for subset in combinations(neutral, size):
            for extra, used in charged:
                starts = tuple(sorted((*subset, *extra)))
                tail = tail_bound(charge - used, sieve_tail)
                if not starts:
                    assert tail < gain
                    continue
                numerator = prod(prime + 1 for prime in starts)
                minimum = Fraction(numerator, prod(starts))
                maximum = Fraction(numerator, prod(prime - 1 for prime in starts))
                if minimum > gain or maximum * tail < gain:
                    continue
                target = Fraction(numerator) / gain
                try:
                    depth, width = sweep(starts, target, target * tail)
                    cases = 1
                except OpenBand:
                    if refinement is None:
                        raise
                    cases, depth, width = refine_band(starts, gain, charge - used, refinement, sweep)
                count += cases
                deepest = max(deepest, depth)
                widest = max(widest, width)
    return count, deepest, widest


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--charge", type=int, choices=(0, 1, 2, 3), default=1)
    parser.add_argument("--exponents", nargs="+", type=int, default=[*range(-19, 0), *range(1, 20)])
    parser.add_argument("--sieve-tail", action="store_true")
    parser.add_argument("--refinement-cutoff", type=int)
    parser.add_argument("--adaptive", action="store_true")
    args = parser.parse_args()
    assert args.refinement_cutoff is None or CUTOFF_EXPONENT < args.refinement_cutoff < TAIL_EXPONENT
    print(f"charge {args.charge}; cutoff 2^{CUTOFF_EXPONENT}-1")
    print("J  bounded-start subsets  depth  stack-width" if args.adaptive
          else "J  bounded-start subsets  depth  layer-width")
    total = deepest = widest = 0
    for exponent in args.exponents:
        gain = normalize_gain(Fraction(3)**exponent)
        result = exclude_target(gain, args.charge, args.sieve_tail, args.refinement_cutoff,
                                adaptive_sweep if args.adaptive else closed_sweep)
        print(exponent, *result)
        total += result[0]
        deepest = max(deepest, result[1])
        widest = max(widest, result[2])
    print("totals/maxima", total, deepest, widest)


if __name__ == "__main__":
    main()
