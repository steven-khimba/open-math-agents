"""Check dyadic endpoint residues and the forced fork below a single phase-two root."""

from collections import Counter, deque
from fractions import Fraction
from math import gcd, prod

from sympy import isprime

from h2_3e19_charge_replay import prefix_states
from h2_3e19_phase2_joint_prefixes import passes_joint_tail
from h2_3e19_phase2_small_children import CUTOFF, MIN_INDEX, PHASE_TWO_ABUNDANCE


WHEEL = 3 * 5 * 7 * 17
# Bottom to top. This suffix sends every odd endpoint to 17^-1 modulo 1024.
SUFFIX = (1, 1, 5, 1, 1, 1)
LEAF_EXPONENTS = (13, 17, 19, 31, 61, 89, 107, 127)


def attach(value, cost, modulus):
    return ((value << cost) - 1) % modulus


def unary_starts():
    target = pow(17, -1, 1024)
    for endpoint in range(1, 1024, 2):
        residue = endpoint
        for cost in SUFFIX:
            residue = attach(residue, cost, 1024)
        assert residue == target

    # A = K + 23 and A = 4 times an odd prime, hence K = 5 mod 8.
    starts = set()
    for endpoint in range(WHEEL):
        if gcd(endpoint, WHEEL) != 1:
            continue
        residue = endpoint
        for cost in SUFFIX:
            residue = attach(residue, cost, WHEEL)
            if gcd(residue, WHEEL) != 1:
                break
        else:
            starts.add((endpoint, (5 - sum(SUFFIX)) % 8))

    # Costs are periodic modulo 24 both on the wheel and on K modulo 8.
    assert pow(2, 24, WHEEL) == 1
    inverse_shifts = [pow(2, -h, WHEEL) for h in range(1, 25)]
    pending = deque(starts)
    while pending:
        endpoint, cost = pending.popleft()
        for h, inverse in enumerate(inverse_shifts, 1):
            previous = ((endpoint + 1) * inverse % WHEEL, (cost - h) % 8)
            if gcd(previous[0], WHEEL) == 1 and previous not in starts:
                starts.add(previous)
                pending.append(previous)
    return starts


def check_screened_prefixes():
    starts = unary_starts()
    leaves = [(0, 1)] + [(e, 2**e - 1) for e in LEAF_EXPONENTS]
    assert all(p > CUTOFF and isprime(p) for _, p in leaves[1:])
    lower = PHASE_TWO_ABUNDANCE / (1 + Fraction(1, 1 << (4 * MIN_INDEX)))
    counts = Counter()
    for state in prefix_states(CUTOFF, 12, lower, PHASE_TWO_ABUNDANCE, terminal_is_seed=True):
        if not passes_joint_tail(state, CUTOFF, lower, True, True):
            continue
        endpoints, charge, abundance = state
        dyadic = (abundance.numerator & -abundance.numerator).bit_length() - 1
        odd_part = prod(endpoints) * 3**charge
        for leaf_cost, leaf in leaves:
            if leaf_cost and abundance * Fraction(leaf + 1, leaf) >= PHASE_TWO_ABUNDANCE:
                continue
            if any((attach(odd_part * leaf, h, WHEEL), (dyadic + leaf_cost + h) % 8)
                   in starts for h in range(1, 25)):
                counts[bool(leaf_cost)] += 1
                break
        else:
            raise AssertionError(f"No modular continuation from {state}")
    print(f"Modular continuations: {counts[False]} directly, {counts[True]} with one extra leaf.")


def check_single_root():
    # The four successive odd parts below Q_a return to Q_(a-2).
    # At exponent 4a-H, the quotient numerator is 2^(4a-H) + b.
    offset = 1
    for cost in (1, 1, 1, 5):
        odd = offset + 17
        assert odd % (1 << cost) == 0
        offset = odd >> cost
        assert offset % 2 == 1
    assert offset == 1
    assert 16**3 + 1 == 17 * 241 and isprime(241) and 241 + 1 == 2 * 11**2
    for residue, blocks in ((2, 1), (1, 2)):
        assert (residue - 2 * blocks) % 3 == 0
        print(f"Prime index {residue} modulo 3: fork at depth at most {4 * blocks - 2}.")


if __name__ == "__main__":
    check_single_root()
    check_screened_prefixes()
