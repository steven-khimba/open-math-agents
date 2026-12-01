"""Finite reverse-valuation checks for the fixed odd seed problem."""

from functools import cache


SIEVE_PRIMES = (
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
    43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
)
CERTIFICATES = {
    2: 27,
    4: 72,
    8: 41,
    16: 61,
    32: 84,
    64: 142,
    128: 262,
    256: 532,
    512: 1100,
    1024: 2150,
    2048: 4196,
    4096: 8292,
}


@cache
def preceding_residues(residues, cost):
    """Move back over one edge, rejecting a zero residue at its start."""
    result = []
    for prime, choices in zip(SIEVE_PRIMES, residues, strict=True):
        inverse = pow(2, -cost, prime)
        predecessors = frozenset((value + 1) * inverse % prime for value in choices)
        predecessors -= {0}
        if not predecessors:
            return None
        result.append(predecessors)
    return tuple(result)


def extend_path(last_marker, residues, position, bit):
    if bit == 0:
        return last_marker, residues
    predecessors = preceding_residues(residues, position - last_marker)
    if predecessors is not None:
        return position, predecessors
    return None


def surviving_prefixes(binary_part, precision):
    seed = (1 << binary_part) + 1
    initial_precision = (2 * binary_part).bit_length() - 1
    initial_shift = (1 << initial_precision) - 1
    residues = tuple(frozenset(range(1, prime)) for prime in SIEVE_PRIMES)
    for _ in range(1, initial_precision):
        residues = preceding_residues(residues, 1)
        assert residues is not None

    last_marker = initial_precision - 1
    assert (seed * initial_shift**2 - 1) % (1 << initial_precision) == 0
    states = [(initial_shift, initial_shift, last_marker, last_marker, residues, residues)]
    for position in range(initial_precision, precision):
        extended = []
        for left, right, last_left, last_right, left_residues, right_residues in states:
            # At the next bit the two added terms have odd coefficients,
            # since the seed and both shifts are odd.
            difference_bit = ((seed * left * right - 1) >> position) & 1
            for left_bit in (0, 1):
                right_bit = left_bit ^ difference_bit
                next_left = extend_path(last_left, left_residues, position, left_bit)
                next_right = extend_path(last_right, right_residues, position, right_bit)
                if next_left is None or next_right is None:
                    continue
                new_last_left, new_left_residues = next_left
                new_last_right, new_right_residues = next_right
                extended.append((
                    left + (left_bit << position),
                    right + (right_bit << position),
                    new_last_left,
                    new_last_right,
                    new_left_residues,
                    new_right_residues,
                ))
        states = extended
    return len(states)


if __name__ == "__main__":
    for binary_part, precision in CERTIFICATES.items():
        survivors = surviving_prefixes(binary_part, precision)
        assert survivors == 0
        print(f"Seed 2^{binary_part} + 1: no surviving shift pair at {precision} bits.")
