"""Bound the visible simple-row configurations in the fixed-17029 branch."""

from fractions import Fraction
from functools import cache
from math import ceil, prod
from pathlib import Path
from runpy import run_path

from sympy import factorint


BINARY = run_path(str(Path(__file__).with_name('erdos1052-six-candidate-layer-budget.py')))
SUPPLIERS = BINARY['SUPPLIERS']
W = 17029
REPEATED = {3967, 167772161, W}
PARENT = 1108813087
HORIZON = 10**16
PREFIX = 10**10
SMALL = 10**8
SCALE = 10**30
PROFILES = {
    True: {(16248703, 16248823), (16248703, 33548287, 33554167),
           (16248823, 33548287, 33554167)},
    False: {(1769281, 4194271, 16248703), (1769281, 4194271, 33548287, 33554167),
            (1769281, 4194271, 33548287, 56616991), (1769281, 4194271, 33554167, 56616991),
            (2031103, 4194271, 7594933), (2031103, 4194271, 16248703, 16248823),
            (2031103, 4194271, 16248703, 33548287, 33554167),
            (2031103, 4194271, 16248823, 33548287, 33554167)},
}


def abundance(p):
    return Fraction(p + 1, p)


@cache
def weight(p):
    # weight <= SCALE * log(1 + 1/p) < weight + 2, also at p=1 for log 2.
    u = Fraction(1, 2*p + 1)
    power, total, index = u, Fraction(0), 1
    while 4*SCALE*power >= 1:
        total += 2*power/index
        power *= u*u
        index += 2
    return int(SCALE*total)


def catalogue():
    forests = SUPPLIERS['sparse_cofactor_forests'](2*HORIZON, W)
    roots = set(SUPPLIERS['certify_primes']([m for m, _, _ in forests]))
    roots.update(SUPPLIERS['FORCED_PARENT'])
    assert len(roots) == 1193
    children = {}
    prime_factors = set()
    for p in roots:
        factors = {int(q): int(k) for q, k in factorint(p + 1).items()}
        assert prod(q**k for q, k in factors.items()) == p + 1
        prime_factors.update(factors)
        children[p] = set(factors) - REPEATED - {2}
        assert children[p] <= roots and all(factors[q] == 1 for q in children[p])
    assert SUPPLIERS['certify_primes'](sorted(prime_factors)) == tuple(sorted(prime_factors))
    terminals = {p for p, leaves in children.items() if not leaves}
    assert len(terminals) == 31
    # Fresh module namespace in this standalone replay.
    BINARY['terminal_tail'].__globals__['PRIME_TEST_LIMIT'] = HORIZON
    remainder = BINARY['terminal_tail'](W) - sum(Fraction(2, p+1) for p in terminals
                                                  if p > BINARY['TERMINAL_CUTOFF'])
    assert 0 < remainder < 1
    tail_factor = Fraction(HORIZON+1, HORIZON-1)**len(terminals) / (1 - remainder)
    tail_log_bound = Fraction(2*len(terminals), HORIZON-1) + remainder/(1-remainder)
    return sorted(roots), children, tail_factor, tail_log_bound


def branch(present, roots, children, tail_factor, tail_log_bound):
    @cache
    def descendants(p):
        return {p}.union(*(descendants(child) for child in children[p]))

    mandatory = {p for group in BINARY['small_groups'](W) for p in group}
    mandatory.update({31, 34057, 68113, 155383, 126943, 131071, 524287, 544927, 544903, 1048573})
    if present:
        mandatory.update({PARENT, 2031103, 4194271})
    mandatory = set().union(*(descendants(p) for p in mandatory))
    fixed_parent = {child: p for p in mandatory for child in children[p]}
    assert len(fixed_parent) == sum(len(children[p]) for p in mandatory)

    def eligible(p):
        if p in mandatory or (not present and PARENT in descendants(p)):
            return False
        return all(fixed_parent.get(child, q) == q for q in descendants(p) for child in children[q])

    candidates = [p for p in roots if eligible(p)]
    bits = [(1 << i) for i in range(len(candidates))]
    weights = [weight(p) for p in candidates]
    ancestor_masks = []
    conflict_masks = []
    for p in candidates:
        ancestor_masks.append(sum(bit for q, bit in zip(candidates, bits) if p in descendants(q)))
        conflict_masks.append(sum(bit for q, bit in zip(candidates, bits)
                                  if any(s != p and children[s] & children[p] for s in descendants(q))))

    def mask_weight(mask):
        total = 0
        while mask:
            bit = mask & -mask
            total += weights[bit.bit_length()-1]
            mask ^= bit
        return total

    full_mask = sum(bits)
    initial = sum(weight(p) for p in mandatory)
    lower = weight(1) - 1 - 2*len(roots) - ceil(SCALE*tail_log_bound)
    upper = weight(1) + 2
    profiles = set()
    common = set(candidates)
    base_product = prod(abundance(p) for p in mandatory)
    exact_threshold = 2 - Fraction(1, 2**798)

    def search(profile=None):
        enforce = set(profile or ())
        must_include = sum(bit for p, bit in zip(candidates, bits) if p in enforce)
        must_exclude = sum(bit for p, bit in zip(candidates, bits) if p < SMALL and p not in enforce)

        def visit(mask, chosen, current, remaining):
            if current > upper or current + remaining < lower:
                return False
            bit = mask & -mask
            i = bit.bit_length() - 1
            if not mask or (profile is None and candidates[i] > PREFIX):
                selected = {p for p, flag in zip(candidates, bits) if chosen & flag}
                if profile is None:
                    profiles.add(tuple(sorted(p for p in selected if p < SMALL)))
                    common.intersection_update(selected)
                    return False
                exact = base_product * prod(abundance(p) for p in selected)
                return exact < 2 and exact*tail_factor > exact_threshold
            remove = mask & ancestor_masks[i]
            if profile is None or not remove & must_include:
                if visit(mask ^ remove, chosen, current, remaining-mask_weight(remove)):
                    return True
            remove = mask & (bit | conflict_masks[i])
            if profile is None or (not bit & must_exclude and not (remove ^ bit) & must_include):
                return visit(mask ^ remove, chosen | bit, current+weights[i], remaining-mask_weight(remove))
            return False

        return visit(full_mask, 0, initial, sum(weights))

    search()
    assert profiles == PROFILES[present]
    assert common == ({139501567} if present else {4194271})
    for profile in sorted(profiles):
        assert search(profile), profile
    print(f'P present={present}: {len(profiles)} small profiles, mandatory extras {sorted(common)}. '
          'Every profile has an exact interval match through 10^16.')


def check_parent_orders():
    previous = run_path(str(Path(__file__).with_name('erdos1052-17029-ancestor-horizon.py')))
    expected = {139501567: (23250261, 69750783, 69750783, 23250261),
                1769281: (442320, 353856, 442320, 1769280),
                2031103: (1015551, 112839, 2031102, 2031102)}
    for p, orders in expected.items():
        factors = {int(q): int(k) for q, k in factorint(p-1).items()}
        primes = tuple(sorted(factors))
        assert SUPPLIERS['certify_primes'](list(primes)) == primes
        assert prod(q**n for q, n in factors.items()) == p-1
        for base, correct in zip((2, 3967, 167772161, W), orders, strict=True):
            value = previous['order'](base, p, factors)
            assert value == correct and not previous['allows'](base, value, factors)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    check_parent_orders()
    data = catalogue()
    for present in (False, True):
        branch(present, *data)
