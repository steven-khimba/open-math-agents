"""Finite-state certificate for two pure roots at every Fermat exponent b >= 64."""

from functools import cache
from math import lcm


PRIMES = (3, 5, 7, 11, 13, 19, 37, 41)
SUFFIX_BITS = 40
GAP_PERIOD = lcm(*(
    next(cost for cost in range(1, prime) if pow(2, cost, prime) == 1)
    for prime in PRIMES
))
FROZEN = (-1, ())


@cache
def preceding(masks, gap):
    """Update each residue mask across one reverse edge."""
    predecessor_masks = []
    for prime, mask in zip(PRIMES, masks, strict=True):
        inverse = pow(2, -gap, prime)
        predecessors = 0
        for residue in range(1, prime):
            if (mask >> residue) & 1:
                predecessor = (residue + 1) * inverse % prime
                if predecessor:
                    predecessors |= 1 << predecessor
        if not predecessors:
            return None
        predecessor_masks.append(predecessors)
    return tuple(predecessor_masks)


@cache
def path_options(path):
    """Return the new path state for each possible shift bit."""
    if path == FROZEN:
        return FROZEN, None

    age, masks = path
    wait = ((age + 1) % GAP_PERIOD, masks)
    earlier = preceding(masks, age)
    if earlier is None:
        return wait, None
    if any(mask == 1 << (prime - 1) for prime, mask in zip(PRIMES, earlier, strict=True)):
        return wait, FROZEN
    return wait, (1, earlier)


@cache
def additions(left, right, carry, target_bit):
    """Select the two shift bits with the required binary sum bit."""
    left_options = path_options(left)
    right_options = path_options(right)
    extended = []
    for left_bit in (0, 1):
        right_bit = left_bit ^ carry ^ target_bit
        new_left = left_options[left_bit]
        new_right = right_options[right_bit]
        if new_left is not None and new_right is not None:
            new_carry = (left_bit + right_bit + carry) >> 1
            extended.append((new_left, new_right, new_carry, left_bit, right_bit))
    return tuple(extended)


def prefixes():
    """Enumerate the two post-unit prefixes with sum six modulo 2^40."""
    masks = tuple((1 << prime) - 2 for prime in PRIMES)
    for _ in range(max(PRIMES) - 1):
        masks = preceding(masks, 1)
        assert masks is not None
    assert preceding(masks, 1) == masks
    initial = (1, masks)

    paths = [(initial, initial, 0, 0, 0)]
    for bit in range(SUFFIX_BITS):
        paths = [
            (next_left, next_right, next_carry,
             left_value + (left_bit << bit), right_value + (right_bit << bit))
            for left, right, carry, left_value, right_value in paths
            for next_left, next_right, next_carry, left_bit, right_bit in
            additions(left, right, carry, (6 >> bit) & 1)
        ]
    assert len(paths) == 26

    states = set()
    for left, right, carry, left_value, right_value in paths:
        left_constant = left_value + 1
        right_constant = right_value + 1
        assert left_constant + right_constant == 8 + (carry << SUFFIX_BITS)
        suffix = (left_constant * right_constant
                  - 8 * (left_constant + right_constant) - carry)
        suffix %= 1 << SUFFIX_BITS
        states.add((left, right, 0, carry, suffix))
    assert len(states) == 20
    return frozenset(states)


def advance(states):
    """Apply one bit of the constant target block to every tagged state."""
    return frozenset(
        (next_left, next_right, next_carry, constant_bit, suffix)
        for left, right, carry, constant_bit, suffix in states
        for next_left, next_right, next_carry, _, _ in
        additions(left, right, carry, constant_bit)
    )


def accepts_suffix(left, right, carry, suffix):
    states = {(left, right, carry)}
    for bit in range(SUFFIX_BITS):
        states = {
            (next_left, next_right, next_carry)
            for path_left, path_right, current_carry in states
            for next_left, next_right, next_carry, _, _ in
            additions(path_left, path_right, current_carry, (suffix >> bit) & 1)
        }
        if not states:
            return False
    return True


def verify():
    assert GAP_PERIOD == 180
    history = [prefixes()]
    for _ in range(324):
        history.append(advance(history[-1]))
    assert history[144] == history[324]
    assert max(map(len, history)) == 89

    def has_accepting_suffix(position):
        return any(
            accepts_suffix(left, right, carry, suffix)
            for left, right, carry, _, suffix in history[position]
        )

    # The constant block has length b - 3 - SUFFIX_BITS = b - 43.
    for b in (64, 128, 256):
        assert not has_accepting_suffix(b - 3 - SUFFIX_BITS)

    cycle_start, period = 144, 180

    def cycle_position(b):
        return cycle_start + (b - 3 - SUFFIX_BITS - cycle_start) % period

    # Modulo 180, powers of two from exponent 2 onward cycle every 12.
    assert period == 4 * 45 and pow(2, 12, 45) == 1
    positions = [cycle_position(1 << exponent) for exponent in range(9, 21)]
    assert positions == [289, 261, 205, 273, 229, 321, 145, 153, 169, 201, 265, 213]
    assert not any(has_accepting_suffix(position) for position in positions)

    surviving_residues = [
        residue for residue in range(period)
        if has_accepting_suffix(cycle_position(residue))
    ]
    assert surviving_residues == [0, 178, 179]
    assert {residue % 45 for residue in surviving_residues}.isdisjoint(
        pow(2, exponent, 45) for exponent in range(12)
    )
    print("Every power-of-two b >= 64 rejected; reachable-set period 180.")
    print("For b >= 187, surviving b modulo 180:", surviving_residues)


if __name__ == "__main__":
    verify()
