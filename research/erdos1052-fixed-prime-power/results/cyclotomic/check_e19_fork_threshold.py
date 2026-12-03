"""Check the exact constants and screened leaf bounds for the e19 fork bound."""

from fractions import Fraction

from check_three_pure_ray_gains import passes_prime_screen
from check_two_pure_ray_gains import is_prime


MERSENNE_FACTORS = {
    11: 23,
    23: 47,
    29: 233,
    37: 223,
    41: 13367,
    43: 431,
    47: 2351,
    53: 6361,
    59: 179951,
    67: 193707721,
    71: 228479,
    73: 439,
}


def high_charged_labels(cost, count, cutoff):
    """Generate componentwise lower bounds on the smallest true labels."""
    shift = 2 * 3**cost
    while shift - 1 <= cutoff:
        shift *= 2
    for _ in range(80):
        if passes_prime_screen(shift - 1):
            yield shift - 1
            count -= 1
            if count == 0:
                return
        shift *= 2
    for _ in range(count):
        yield shift - 1
        shift *= 2


def high_mass(leaf_bits, cap):
    # All exponents above the checked range contribute at most the geometric tail.
    neutral = sum(
        (Fraction(1, 2**b - 1) for b in range(leaf_bits + 1, 120)
         if is_prime(b) and passes_prime_screen(2**b - 1)),
        Fraction(1, 2**118),
    )
    best = [Fraction()] * (cap + 1)
    for charge in range(1, cap + 1):
        for p in high_charged_labels(charge, cap // charge, 2**leaf_bits):
            for budget in range(cap, charge - 1, -1):
                best[budget] = max(best[budget], best[budget - charge] + Fraction(1, p))
    return neutral + best[-1]


def low_neutral_exponents(leaf_bits):
    candidates = {b for b in range(7, leaf_bits + 1) if is_prime(b)}
    return candidates.difference(MERSENNE_FACTORS)


def check_threshold(leaf_bits, supplier_bits, gap_bits, charges, excess, upper):
    delta = Fraction(1, 2**gap_bits)
    high = high_mass(leaf_bits, 13 - charges)
    high_bound = high / 16 + high**2
    neutral_count = len(low_neutral_exponents(leaf_bits))
    coefficient = max(
        2 * ((neutral_count + leaf_charge - excess) // 2)
        + Fraction(3, 2) * (14 - leaf_charge)
        for leaf_charge in range(charges, 14)
    )
    low_bound = coefficient / (2**supplier_bits - 1)

    target = Fraction(4782969, 4194304)
    assert 2**50 > gap_bits + 11
    assert target / 2**(gap_bits + 11) < delta / 1024
    assert target < Fraction(23, 20)
    required_loss = Fraction(1023, 1024) * Fraction(20, 23) * delta
    assert high_bound + low_bound < upper * delta < required_loss

    print(f"Leaf labels at most 2^{leaf_bits}; supplier label at most 2^{supplier_bits}")
    print("Allowed low neutral exponents:", sorted(low_neutral_exponents(leaf_bits)))
    print(f"Omitted log gain < ({upper}) * 2^-{gap_bits}")
    print(f"Required log gain > (1023/1024)*(20/23) * 2^-{gap_bits}")


if __name__ == "__main__":
    for exponent, factor in MERSENNE_FACTORS.items():
        candidate = 2**exponent - 1
        assert 1 < factor < candidate and candidate % factor == 0
    check_threshold(67, 74, 69, 3, 1, Fraction(81, 100))
    check_threshold(52, 62, 57, 5, 3, Fraction(79, 100))
