"""Replay normalized abundance restrictions on pure negative binary layers."""

from fractions import Fraction
from functools import cache, lru_cache
from itertools import combinations
from math import isqrt, prod
from pathlib import Path
from runpy import run_path


HORIZON = 12
VERTEX_MODULI = (3, 5, 7, 11, 13, 19, 29, 37, 113, 421)
EXPONENT_MODULI = (3, 5, 7)
MODULUS = 1260


def viable_profiles(binary_index, horizon=HORIZON, *, vertex_moduli=VERTEX_MODULI):
    """Return possible visible sums, path counts, and presence of the second terminal."""
    unit = 1 << horizon
    powers = tuple(pow(2, binary_index, p) for p in vertex_moduli)

    @cache
    def vertex_allowed(exponent, offset):
        return all(
            (power * pow(2, exponent, p) - offset) % p not in (0, p - 1)
            for p, power in zip(vertex_moduli, powers)
        )

    def terminal_allowed(exponent):
        return (
            all((binary_index + exponent) % p for p in EXPONENT_MODULI)
            and vertex_allowed(exponent, 1)
        )

    @cache
    def further_weights(exponent, offset):
        weights = {0}
        for cost in range(1, horizon - exponent + 1, 2):
            next_exponent = exponent + cost
            next_offset = (offset << cost) + 1
            if vertex_allowed(next_exponent, next_offset):
                contribution = 1 << (horizon - next_exponent)
                weights.update(contribution + w for w in further_weights(next_exponent, next_offset))
        return weights

    # The negative-layer estimate already forces 2x-1 and its parent 4x-3.
    if not terminal_allowed(1) or not vertex_allowed(2, 3):
        return set()
    compulsory = (unit // 2) + (unit // 4)
    profiles = {(compulsory + extra, 1, False) for extra in further_weights(2, 3)}
    for exponent in range(3, horizon + 1, 2):
        if not terminal_allowed(exponent):
            continue
        initial = 1 << (horizon - exponent)
        weights = {initial + extra for extra in further_weights(exponent, 1)}
        previous = profiles.copy()
        profiles.update(
            (total + weight, count + 1, second or exponent == 3)
            for total, count, second in previous
            for weight in weights
            if total + weight < unit
        )
    return {
        (total, count, second)
        for total, count, second in profiles
        if total < unit <= total + count + 2
    }


def is_prime(n):
    return n == 2 or (n > 2 and n % 2 == 1
                      and all(n % q for q in range(3, isqrt(n) + 1, 2)))


def verify_small_dyadic_parts(verify_gap):
    # The k=1 proof excludes B>=3 using the odd terminal offsets.
    assert 1 - Fraction(1, 16) - Fraction(1, 32) > Fraction(16, 21)
    assert Fraction(4, 3) > Fraction(1319, 1000)
    verify_gap(Fraction(1319, 1000), Fraction(2), omit_three=True)

    # At k=2, B=2, the log correction after the initial term
    # (or after the index-3 term when present) starts at index 5.
    correction = Fraction(16, 15 * 4**5)
    lower, upper = Fraction(1245, 1000), Fraction(1252, 1000)
    assert lower < Fraction(5, 4) * (1 - correction) < Fraction(5, 4) < upper
    verify_gap(lower, upper, omit_three=True)
    center = Fraction(16, 13)
    verify_gap(center * (1 - correction), center, omit_three=True)

    # Strictly more abundance in the signed factor of any other negative layer.
    assert Fraction(3, 4) > Fraction(16, 105)
    assert Fraction(8, 5) / (1 - Fraction(8, 105)) == Fraction(168, 97)
    assert Fraction(97, 84) > Fraction(65, 64)
    print("At k=2, d=3 is the only possible pure negative layer.")


def verify_larger_dyadic_part(k, horizon, small_primes):
    """Exclude the single residue left after the modulus-1260 screen."""
    binary_index = 315 * k
    period = 2 * binary_index
    fermat_number = (1 << k) + 1
    small_moduli = tuple(p for p in small_primes if pow(2, period, p) == 1)
    moduli = (*small_moduli, fermat_number)
    assert k >= 16 and k & (k - 1) == 0
    assert horizon % 2 == 0 and horizon < 3 * k and binary_index >= horizon + 3
    assert all(1 < p < 1 << binary_index and p % 2 for p in moduli)
    assert all(pow(2, period, p) == 1 for p in moduli)
    residues = [tuple(pow(2, binary_index, p) for p in small_moduli)]
    for _ in range(horizon):
        residues.append(tuple(2 * r % p for r, p in zip(residues[-1], small_moduli)))
    fermat_mask = (1 << k) - 1

    @lru_cache(maxsize=16384)
    def allowed(exponent, offset):
        if any((r - offset) % p in (0, p - 1)
               for r, p in zip(residues[exponent], small_moduli)):
            return False
        # Modulo 2^k+1, 2^B is -1 and the k-bit digits have alternating signs.
        block, inner = divmod(exponent, k)
        residue = (1 << inner) * (-1 if block % 2 == 0 else 1)
        folded = (offset & fermat_mask) - ((offset >> k) & fermat_mask) + (offset >> (2 * k))
        return (residue - folded) % fermat_number not in (0, fermat_number - 1)

    def advance(exponent, endpoint):
        last, offset = endpoint
        cost = exponent - last
        if cost % 2:
            offset = (offset << cost) + 1
            if allowed(exponent, offset):
                return exponent, offset
        return None

    def path_upper(first, endpoint, cutoff):
        """Upper bound a path's remaining weight in units of 2^-cutoff."""
        weight = 1  # Geometric tail beyond the cutoff.
        while first <= cutoff:
            first_odd_step = first + (endpoint[0] - first + 1) % 2
            for exponent in range(first_odd_step, cutoff + 1, 2):
                successor = advance(exponent, endpoint)
                if successor is not None:
                    # Any later first step is at least two scales later.
                    weight += 1 << (cutoff - exponent)
                    first, endpoint = exponent + 1, successor
                    break
            else:
                break
        return weight

    terminals = {
        e for e in range(3, horizon + 1, 2)
        if all((binary_index + e) % p for p in EXPONENT_MODULI) and allowed(e, 1)
    }

    # The integer deficit is 2^(e-1) times one minus the visible sum.
    pending = [(3, 1, ((2, 3),))]
    visited = 0
    while pending:
        e, deficit, endpoints = pending.pop()
        visited += 1
        if len(endpoints) == 1 and e > 2 * k - 1:
            continue
        if len(endpoints) == 2:
            last, offset = endpoints[1]
            second = last - offset.bit_length() + 1
            if e > second + max(8, 1 + 4 * (second - 1) // 315):
                continue
            # Until the third terminal the first two stems occupy each
            # scale through e-2, as encoded by the endpoint offset bits.
            left, right = (offset << (e - 1 - last) for last, offset in endpoints)
            if ((left ^ right) >> 1) != (1 << (e - 2)) - 1:
                continue
        if len(endpoints) == 3 and k.bit_length() <= 15775:
            last, offset = endpoints[2]
            third = last - offset.bit_length() + 1
            fourth_limit = third + max(83, 21 + 4 * (third + 1) // 315)
            if e >= fourth_limit:
                continue
        if e > horizon:
            assert deficit > len(endpoints) + 1, (k, horizon, deficit, len(endpoints))
            continue

        cutoff = min(horizon, e + 24 + e % 2)
        unseen = sum(2 << (cutoff - j) for j in range(e, cutoff + 1) if j in terminals)
        tail = unseen + sum(path_upper(e, endpoint, cutoff) for endpoint in endpoints)
        # The unseen terminal tail beyond this even cutoff is at most
        # 4/3 units, so a deficit of tail+2 or more is impossible.
        if tail + 1 < deficit << (cutoff - e + 1):
            continue

        next_deficit = 2 * deficit
        if len(endpoints) == 1:
            # The second terminal starts precisely at the first missing
            # scale of the compulsory stem.
            successor = advance(e, endpoints[0])
            if successor is not None and e < 2 * k - 1:
                pending.append((e + 1, next_deficit - 1, (successor,)))
            if e in terminals:
                pending.append((e + 1, next_deficit - 1, (*endpoints, (e, 1))))
            continue
        choices = [(next_deficit, ())]
        for endpoint in endpoints:
            successor = advance(e, endpoint)
            stay = [(remaining, updated + (endpoint,)) for remaining, updated in choices]
            if successor is not None:
                stay.extend((remaining - 1, updated + (successor,))
                            for remaining, updated in choices if remaining > 1)
            choices = stay
        for remaining, updated in choices:
            pending.append((e + 1, remaining, updated))
            if e in terminals and remaining > 1:
                pending.append((e + 1, remaining - 1, (*updated, (e, 1),)))
    return visited


def verify_two_terminal_offset():
    # Up through the first eight vertices, the secondary stem is unary
    # with cost one. In residue classes of B=0 modulo 1260 its vertex
    # at offset K+j is 2^(K+j) - 2^(j+1) + 1.
    survivors = list(range(1, MODULUS, 2))
    for modulus, count in zip(
        (11, 5, 13, 37, 29, 113, 127, 421),
        (126, 63, 21, 7, 4, 3, 2, 1),
    ):
        assert pow(2, MODULUS, modulus) == 1
        survivors = [
            offset for offset in survivors
            if all(
                (pow(2, offset + j, modulus) - pow(2, j + 1, modulus) + 1)
                % modulus not in (0, modulus - 1)
                for j in range(8)
            )
        ]
        assert len(survivors) == count
    assert survivors == [1]

    # The first return to the compulsory stem cannot follow one, two,
    # three or four pairs on the second stem.
    for pairs, modulus, index in ((1, 13, 1), (2, 31, 0), (3, 127, 0), (4, 7, 0)):
        assert pow(2, MODULUS, modulus) == 1
        assert ((1 << (2*pairs + 1 + index)) - (1 if index == 0 else 3)) % modulus == 0
    print('A pure negative layer with two terminals requires K = 1 modulo 1260.')


def verify_positive_layers(verify_gap):
    """Exclude positive pure layers at every even B >= 4."""
    # For B >= 36, the existing pure-forest gap below two suffices.
    assert Fraction(2, 1 + Fraction(1, 1 << 36)) > 2 - Fraction(1, 20_000_000_000)

    for binary_index in range(10, 36, 2):
        x = 1 << binary_index
        center = Fraction(2 * x, x + 1)
        tail = Fraction(1, x * (x * x - 1))
        count, _ = verify_gap(center, center / (1 - tail))
        print(f'No pure positive layer at B={binary_index}: {count:,} states.')

    for binary_index, known_primes, first_unknown, required in (
        (4, (3, 5, 7), 11, ()),
        (6, (5, 7), 11, (3,)),  # B = 2b and b = 3 force 3 | d.
        (8, (3,), 5, ()),
    ):
        x = 1 << binary_index
        tail = Fraction(1, x**(first_unknown - 2) * (x * x - 1))
        count = 0
        for length in range(len(known_primes) + 1):
            for present in combinations(known_primes, length):
                present = required + present
                center = Fraction(2)
                for size in range(len(present) + 1):
                    for subset in combinations(present, size):
                        exponent = prod(subset)
                        power = x**exponent
                        center *= Fraction(power, power + 1)**((-1)**size)
                states, _ = verify_gap(center * (1 - tail), center / (1 - tail))
                count += states
        print(f'No pure positive layer at B={binary_index}: {count:,} states.')


def verify():
    assert all(pow(2, MODULUS, p) == 1 for p in VERTEX_MODULI)
    surviving = [b for b in range(0, MODULUS, 4) if viable_profiles(b)]
    assert surviving == [0]
    print(f'For B divisible by 4 and B >= 13, surviving residues modulo {MODULUS}: {surviving}')

    # B=4 is below the normalized cutoff, B=8 fails the Mersenne
    # exponent test, and B=12 can use a one-bit shorter cutoff.
    pure_gap = run_path(str(Path(__file__).with_name('erdos1052-pure-prime-layer-gap.py')))
    lower, upper = Fraction(1060, 1000), Fraction(1142, 1000)
    assert lower < Fraction(17, 16) * (1 - Fraction(2, 16**3)) < Fraction(17, 16) < upper
    pure_gap['verify_gap'](lower, upper, omit_three=True)
    assert (8 + 1) % 3 == 0
    assert not viable_profiles(12, horizon=11)

    # If B = 4b or 8b and 315 divides odd b, one larger residue remains.
    four_moduli = (*VERTEX_MODULI, 17)
    eight_moduli = (7, 19, 31, 127, 181, 257)
    assert all(pow(2, 2520, p) == 1 for p in four_moduli)
    assert all(pow(2, 5040, p) == 1 for p in eight_moduli)
    assert not viable_profiles(1260, vertex_moduli=four_moduli)
    assert not viable_profiles(2520, horizon=20, vertex_moduli=eight_moduli)
    print('No pure negative layer at k=4 or k=8.')

    small_primes = tuple(p for p in range(3, 2000, 2) if is_prime(p))
    larger_horizons = {
        16: 40, 32: 76, 64: 144, 128: 272, 256: 528,
        512: 1040, 1024: 2064, 2048: 4112, 4096: 8208, 8192: 16400,
    }
    for k, horizon in larger_horizons.items():
        states = verify_larger_dyadic_part(k, horizon, small_primes)
        print(f'No pure negative layer at k={k}: cutoff {horizon}, {states:,} states.')

    verify_small_dyadic_parts(pure_gap['verify_gap'])
    verify_positive_layers(pure_gap['verify_gap'])
    verify_two_terminal_offset()


if __name__ == '__main__':
    verify()
