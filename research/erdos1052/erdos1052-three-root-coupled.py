"""Certify small three-root Fermat seeds by coupling dyadic and odd moduli."""

from functools import lru_cache
from itertools import product
from math import gcd, lcm


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
CERTIFICATES = {2: (200, 27703), 4: (110, 2816), 8: (99, 2745), 16: (84, 969),
                32: (112, 2403), 64: (160, 2750)}


def quotient_residues(b, seed, prime):
    """Return the even period and the exponent classes for each quotient residue."""
    lifted = seed % prime == 0
    modulus = prime * seed if lifted else prime
    order = 1
    while pow(2, b * order, modulus) != 1:
        order += 1
    period = lcm(order, 2)
    residues = {}
    for exponent in range(1, period):
        if gcd(exponent, period) != 1:
            continue
        numerator = pow(2, b * exponent, modulus) + 1
        if lifted:
            value, remainder = divmod(numerator % modulus, seed)
            assert remainder == 0
        else:
            value = numerator * pow(seed, -1, prime) % prime
        residues.setdefault(value, []).append(exponent)
    return period, residues, sum(1 << value for value in residues)


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


@lru_cache(maxsize=524288)
def preceding(masks, gap):
    result = []
    for prime, mask in zip(PRIMES, masks, strict=True):
        inverse = pow(2, -gap, prime)
        earlier = 0
        for residue in members(mask):
            earlier |= 1 << ((residue + 1) * inverse % prime)
        earlier &= ~1
        if not earlier:
            return None
        result.append(earlier)
    return tuple(result)


@lru_cache(maxsize=524288)
def root_mask(mask, power, offset, prime):
    result = 0
    for residue in members(mask):
        result |= 1 << ((power * residue - offset) % prime)
    return result


@lru_cache(maxsize=262144)
def multiply_masks(left, right, prime):
    result = 0
    for x in members(left):
        for y in members(right):
            result |= 1 << (x * y % prime)
    return result


def verify_seed(b, precision):
    seed = (1 << b) + 1
    data = tuple(quotient_residues(b, seed, prime) for prime in PRIMES)

    @lru_cache(maxsize=262144)
    def exponent_classes(index, possible):
        _, residues, _ = data[index]
        return tuple(m for value in members(possible) for m in residues[value])

    def compatible(arms):
        earlier_constraints = []
        for index, prime in enumerate(PRIMES):
            period, _, allowed = data[index]
            if any(masks[index].bit_count() == prime - 1 for _, _, masks in arms):
                continue  # Keeping this state is a safe relaxation.
            masks = []
            for value, marker, earlier in arms:
                prefix = value & ((1 << marker) - 1)
                masks.append(root_mask(earlier[index], pow(2, marker, prime), prefix % prime, prime))
            left, middle, right = sorted(masks)
            pair = multiply_masks(left, middle, prime)
            possible = multiply_masks(pair, right, prime) & allowed
            if not possible:
                return False
            if possible == allowed:
                continue
            classes = exponent_classes(index, possible)
            for other_period, others in earlier_constraints:
                common = gcd(period, other_period)
                if common > 2 and not ({r % common for r in classes} & {r % common for r in others}):
                    return False
            earlier_constraints.append((period, classes))
        return True

    initial = (4 * b).bit_length() - 1 if b >= 4 else (2 * b).bit_length() - 1
    masks = tuple((1 << prime) - 2 for prime in PRIMES)
    for _ in range(initial - 1):
        masks = preceding(masks, 1)
        assert masks is not None
    first = ((1 << initial) - 1, initial - 1, masks)
    states = {(first,) * 3}
    peak = 1
    for position in range(initial, precision):
        candidates = set()
        for arms in states:
            extensions = []
            for value, marker, masks in arms:
                earlier = preceding(masks, position - marker)
                extensions.append((value | (1 << position), position, earlier) if earlier else None)
            left, middle, right = (arm[0] for arm in arms)
            parity = ((seed * left * middle * right + 1) >> position) & 1
            for i, j in product((0, 1), repeat=2):
                bits = (i, j, parity ^ i ^ j)
                selected = tuple(extensions[k] if bit else arms[k] for k, bit in enumerate(bits))
                if None not in selected:
                    candidates.add(tuple(sorted(selected)))
        states = {candidate for candidate in candidates if compatible(candidate)}
        peak = max(peak, len(states))
        if not states:
            return position + 1, peak
    raise AssertionError(f'Unresolved at b={b} through {precision} bits: {len(states)} states.')


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    for b, (precision, peak) in CERTIFICATES.items():
        assert verify_seed(b, precision) == (precision, peak)
        print(f'b={b}: rejected at {precision} bits (peak {peak:,} states).')


if __name__ == '__main__':
    verify()
