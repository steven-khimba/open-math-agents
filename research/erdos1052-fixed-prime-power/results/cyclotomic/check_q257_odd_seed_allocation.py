from fractions import Fraction
from functools import cache
from itertools import product
from math import prod

from check_high_height_gain_allocation import MAX_CHARGE, NEUTRAL_TAIL, normalized_power
from check_internal_three_supplier import SMALL_SIEVE, charged_path_cap
from check_isolated_three_charge_cap import TRIAL_PRIMES, allowed_charge_starts
from check_q257_binary_seed_height import merge


Q = 257
CUTOFF = 1_000_000
PREFIX = 4
SCALE = 1 << 72
MERSENNE_CAPS = (
    (7, Fraction(56, 45)),
    (31, Fraction(224, 213)),
    (127, Fraction(112, 111)),
)


@cache
def factors(n):
    answer = {}
    for p in TRIAL_PRIMES:
        if p*p > n:
            break
        while n % p == 0:
            answer[p] = answer.get(p, 0) + 1
            n //= p
    if n > 1:
        answer[n] = 1
    return answer


@cache
def closure(p):
    return frozenset({p}.union(*(closure(r) for r in factors(p+1) if r not in (2, Q))))


def rounded_product(scaled, factor):
    return (scaled * factor.numerator + factor.denominator - 1) // factor.denominator


def could_reach(factor, scaled_tail, target):
    return (
        factor.numerator * scaled_tail * target.denominator
        >= factor.denominator * SCALE * target.numerator
    )


def off_path_tails(starts):
    _, max_core_span, _ = normalized_power(Q, MAX_CHARGE)
    candidates = [charged_path_cap(Q, p, 6) for p in starts[PREFIX:]]
    p0, step = 1027, 1542
    p = p0 + step * ((CUTOFF-p0)//step + 1)
    virtual = []
    while len(virtual) < max_core_span:
        if all(p % divisor for divisor in SMALL_SIEVE):
            virtual.append(Fraction(p+1, p-1))
        p += step
    tail = [rounded_product(SCALE, NEUTRAL_TAIL)]
    for cap in sorted(candidates + virtual, reverse=True):
        tail.append(rounded_product(tail[-1], cap))
    return tail


@cache
def marked_path_bands(p, depth, min_side_child):
    own_gain = Fraction(p+1, p)
    if depth == 0:
        return [(own_gain, Fraction(p+1, p-1))]
    negative = p % 3 == 2
    fallback = min((4 if negative else 2)*min_side_child, 2*Q, 256)
    bands = [(own_gain, own_gain * Fraction(fallback*p, fallback*p-2))]
    for b in range(2 if negative else 1, 9, 2):
        multiplier = 2**b
        if multiplier >= fallback:
            break
        supplier = multiplier*p-1
        if supplier == Q or any(supplier % d == 0 and supplier != d for d in SMALL_SIEVE):
            continue
        bands.extend(
            (own_gain*lo, own_gain*hi)
            for lo, hi in marked_path_bands(supplier, depth-1, min_side_child)
        )
    return merge(bands)


def ownership_options(starts):
    controlled = dict(MERSENNE_CAPS)
    controlled.update((p, charged_path_cap(Q, p, 6)) for p in starts[:PREFIX])
    subtrees = {p: closure(p) for p in controlled}
    min_uncontrolled = min(8191, starts[PREFIX] if len(starts) > PREFIX else CUTOFF+1)
    for choices in product(range(3), repeat=len(controlled)):
        owner = dict(zip(controlled, choices))
        selected = [p for p in controlled if owner[p]]
        if any(
            owner[r] != owner[p] for p in selected for r in subtrees[p] if r in owner
        ):
            continue
        if any(
            subtrees[p] & subtrees[r] and p not in subtrees[r] and r not in subtrees[p]
            for p in selected for r in selected if p < r
        ):
            continue
        caps = [Fraction(1), Fraction(1)]
        forced = [set(), set()]
        for p in selected:
            packet = owner[p]-1
            caps[packet] *= controlled[p]
            forced[packet].update(subtrees[p])
        floors = [prod(Fraction(p+1, p) for p in labels) for labels in forced]
        min_children = [min(labels | {min_uncontrolled}) for labels in forced]
        core_span = sum(factors(p+1)[2] for p in forced[0])
        binary_charge = sum(factors(p+1).get(Q, 0) for p in forced[1])
        yield caps, floors, min_children, core_span, binary_charge


def surviving_lanes():
    starts = allowed_charge_starts(Q, CUTOFF)
    assert starts == [4111, 16447, 105883, 263167, 414283, 460543, 528391]
    neutral_tail = off_path_tails(starts)
    options = tuple(ownership_options(starts))
    survives = {}
    three_gain = Fraction(4, 3)
    for u in range(1, MAX_CHARGE+1):
        R, D, Q_power = normalized_power(Q, u)
        binary_low = R / (1 + Fraction(1, 2**24))
        core_low = 2/R / (1 + Fraction(1, Q_power))
        ceilings = [2/R, R]
        lower = [core_low, binary_low]
        for caps, floors, min_children, core_spend, binary_spend in options:
            if core_spend > D or binary_spend > u-1:
                continue
            if any(floor >= ceiling for floor, ceiling in zip(floors, ceilings)):
                continue
            for marked_side in (0, 1):
                if marked_side in survives.get(u, set()):
                    continue
                core_remaining = D-core_spend-(3 if marked_side == 0 else 0)
                if core_remaining < 0:
                    continue
                tails = [neutral_tail[core_remaining], neutral_tail[u-1-binary_spend]]
                other = 1-marked_side
                if not could_reach(caps[other], tails[other], lower[other]):
                    continue
                for lo, hi in marked_path_bands(5, 6, min_children[marked_side]):
                    if floors[marked_side]*three_gain*lo >= ceilings[marked_side]:
                        continue
                    if could_reach(caps[marked_side]*three_gain*hi, tails[marked_side], lower[marked_side]):
                        survives.setdefault(u, set()).add(marked_side)
                        break
    return survives


if __name__ == "__main__":
    assert all(charged_path_cap(Q, p, 6) <= cap for p, cap in MERSENNE_CAPS)
    survivors = surviving_lanes()
    assert len(survivors) == 57
    assert all(len(sides) == 1 for sides in survivors.values())
    assert sum(0 in sides for sides in survivors.values()) == 30
    print("unexcluded", len(survivors))
    print("core", [u for u, sides in survivors.items() if 0 in sides])
    print("binary", [u for u, sides in survivors.items() if 1 in sides])
    print("excluded", [u for u in range(1, MAX_CHARGE+1) if u not in survivors])
