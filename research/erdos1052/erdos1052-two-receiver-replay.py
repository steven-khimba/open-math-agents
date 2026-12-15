"""Replay exact arithmetic behind the two-receiver research notes."""

from fractions import Fraction
from math import gcd, isqrt


def is_prime(number):
    return number >= 2 and all(number % d for d in range(2, isqrt(number) + 1))


def check_disjoint_fragment():
    q, r, u, v, z = 19687, 19867, 39373, 39733, 3128814817
    assert all(map(is_prime, (3, q, r, u, v, z, 19, 47, 36497)))
    assert (u, v, z) == (2 * q - 1, 2 * r - 1, 2 * (2 * q - 1) * (2 * r - 1) - 1)
    full_support = 8 * q * r
    delta = 4 * (q + r) - 1
    assert (full_support, delta) == (3128973032, 158215)
    assert full_support - z == delta

    order = 521469136
    exponent = order // 2
    assert order == 2**4 * 19 * 47 * 36497 and z - 1 == 6 * order
    assert pow(3, order, z) == 1
    assert all(pow(3, order // prime, z) != 1 for prime in (2, 19, 47, 36497))
    assert pow(3, exponent, z) == z - 1
    assert pow(3, exponent, z * z) != z * z - 1
    step = order * z * (q - 1) * (r - 1) * (u - 1) * (v - 1)
    for modulus in (z * z, q, r, u, v):
        assert gcd(3, modulus) == 1 and pow(3, step, modulus) == 1
    assert tuple((pow(3, exponent, p) + 1) % p for p in (q, r, u, v)) == (
        13248, 5722, 32790, 1589
    )
    for cofactor in range(1, 200, 2):
        donor = 2 * z * cofactor - 1
        abundance = Fraction(2 * cofactor * full_support, donor)
        assert abundance - 1 == Fraction(2 * cofactor * delta + 1, donor)
        upper_gap = Fraction(2 * cofactor * (full_support - 2 * delta) - 2, donor)
        assert 2 - abundance == upper_gap
        assert 1 < abundance < 2
    print("Disjoint fragment and unbounded parent progression verified")


def geometric_tail(q, r, threshold):
    """Sum the infinite reciprocal series exactly by splitting at q^H."""
    power = 1
    h = 0
    while power * q <= threshold:
        power *= q
        h += 1

    total = Fraction(0)
    q_power = 1
    for _ in range(1, h + 1):
        q_power *= q
        r_power = r
        while q_power * r_power < threshold:
            r_power *= r
        total += Fraction(r, q_power * r_power * (r - 1))
    total += Fraction(1, power * (q - 1) * (r - 1))

    bound = (Fraction((h + 1) * r, r - 1) + Fraction(q, (q - 1) * (r - 1))) / threshold
    return total, bound


def check_geometric_bound():
    primes = [p for p in range(3, 30, 2) if is_prime(p)]
    checked = 0
    for q in primes:
        for r in primes:
            if q == r:
                continue
            for threshold in range(1, 500):
                actual, bound = geometric_tail(q, r, threshold)
                assert actual <= bound, (q, r, threshold, actual, bound)
                checked += 1
    print(f"Verified {checked} exact infinite geometric sums")


def check_receiver_multiplicity_bound():
    rows = []
    for row in range(3, 2000, 2):
        successor = row + 1
        cost = 0
        while successor % 2 == 0:
            successor //= 2
            cost += 1
        odd_powers = []
        for prime in range(3, isqrt(successor) + 2, 2):
            if successor % prime != 0:
                continue
            power = 1
            while successor % prime == 0:
                successor //= prime
                power *= prime
            odd_powers.append(power)
        if successor > 1:
            odd_powers.append(successor)
        rows.append((row, cost, sorted(odd_powers, reverse=True)))

    for count, primorial in ((2, 15), (3, 105), (4, 1155)):
        for threshold in (15, 30, 100, 1000):
            selected = []
            for row, cost, powers in rows:
                product = 1
                for power in powers[:count]:
                    product *= power
                if len(powers) >= count and product >= threshold:
                    selected.append((row, cost))
            reciprocal_sum = sum((Fraction(1, row) for row, _ in selected), Fraction(0))
            selected_cost = sum(cost for _, cost in selected)
            bound = Fraction(primorial * selected_cost, (2 * primorial - 1) * threshold)
            assert reciprocal_sum <= bound, (count, threshold, reciprocal_sum, bound)
    print("Verified receiver-multiplicity bounds on 999 odd rows")


def check_small_shared_abundance_family():
    fixed_repeated = (7, 19, 31, 37, 271, 387631, 755551)
    assert all(map(is_prime, fixed_repeated))
    fixed_product = 4 * 61
    excesses = (2, 1, 4, 0, 3, 3, 4)
    for prime, excess in zip(fixed_repeated, excesses):
        assert prime % 3 == 1
        fixed_product *= prime
        for exponent in range(1, 6):
            successor = prime**exponent + 1
            dyadic_cost = (successor & -successor).bit_length() - 1
            assert dyadic_cost == 1 + (exponent % 2) * excess
    assert 3**45 + 1 == fixed_product
    primitive_half_orders = {7: 3, 19: 9, 37: 9, 31: 15,
                             271: 15, 387631: 45, 755551: 45, 61: 5}
    for prime, half_order in primitive_half_orders.items():
        order = 2 * half_order
        assert pow(3, order, prime) == 1
        assert all(pow(3, k, prime) != 1 for k in range(1, order))
    assert len(set(primitive_half_orders[p] for p in fixed_repeated)) == 4
    children = (5, 13, 17, 43, 137, 181, 3373, 3461)
    assert all(map(is_prime, children))
    assert all(child % 7 == 6 for child in (13, 181, 3373))
    assert pow(3373, 4, 37) == 1 and pow(3373, 2, 37) == 36
    for prime, order in ((13, 3), (181, 45), (3373, 281), (43, 42)):
        assert pow(3, order, prime) == 1
        assert all(pow(3, k, prime) != 1 for k in range(1, order))
    for prime, order in ((13, 12), (181, 180), (3373, 1124)):
        assert pow(2, order, prime) == 1
        assert all(pow(2, k, prime) != 1 for k in range(1, order))
    assert pow(2, 60, 61) == 1
    assert all(pow(2, 60 // p, 61) != 1 for p in (2, 3, 5))
    assert pow(2, 30, 61) == 60

    for index in range(25):
        exponent = 45 * (122 * index + 1)
        assert pow(3, exponent, 8) == 3
        assert pow(3, exponent, 61) == 60
        assert pow(3, exponent, 61**2) != 61**2 - 1
        modulus = 4 * 61 * 7 * 19
        assert (pow(3, exponent, modulus) + 1) % modulus == 0

    origin = 3**45
    quotient, remainder = divmod(origin + 1, 4 * 61)
    assert remainder == 0
    abundance = Fraction(origin + 1, origin) * Fraction(62, 61)
    assert abundance == Fraction(8 * 31 * quotient, origin)
    print("Verified 25 local shared-abundance configurations")


if __name__ == "__main__":
    check_disjoint_fragment()
    check_geometric_bound()
    check_receiver_multiplicity_bound()
    check_small_shared_abundance_family()
