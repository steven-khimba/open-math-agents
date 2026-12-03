"""Replay numerical restrictions on charged leaves and stars."""

from math import isqrt

ROWS = (
    (17, 9, (7, 1721), 97),
    (41, 20, (8623,), 702225),
    (53, 18, (16249, 7, 47, 89, 7), 2252309),
    (257, 10, (7, 23), 1),
)

for q, height, divisors, expected_odd_part_bound in ROWS:
    h = ((q - 1) & (1 - q)).bit_length() - 1
    step = 2 ** (height + 1 - h)
    for k, divisor in enumerate(divisors, start=1):
        # A proper divisor suffices. No primality test on the divisor is needed.
        assert (2 * pow(q, step * k, divisor) - 1) % divisor == 0
        assert divisor < 2 * q ** (step * k) - 1

    charge_bound = step * (len(divisors) + 1)
    smallest_remaining_leaf = 2 * q ** charge_bound - 1
    c = 2 ** (h - 1)
    bound = ((smallest_remaining_leaf - 2).bit_length() - 1) // c
    largest_odd = bound if bound % 2 else bound - 1
    assert largest_odd == expected_odd_part_bound
    assert 2 ** (c * largest_odd) + 1 < smallest_remaining_leaf
    print(q, height, charge_bound, largest_odd)

print("q, height, charge modulus, admissible residues, least positive charge")
for q, height, _, _ in ROWS:
    h = ((q - 1) & (1 - q)).bit_length() - 1
    modulus = 2 ** (height + 1)
    charge_modulus = 2 ** (height + 1 - h)
    children = [
        2**b - 1
        for b in range(h, height + 1)
        if all((2**b - 1) % divisor for divisor in range(2, isqrt(2**b - 1) + 1))
        and (q != 53 or b != 2)  # Ordinary 3 is already supplied in R1.
    ]
    products = [1]
    for child in children:
        products += [product * (-child) % modulus for product in products]
    admissible = set()
    for product in products:
        target = pow(product, -1, modulus)
        charge = 0
        for bit in range(height + 1 - h):
            partial_modulus = 2 ** (h + bit + 1)
            if pow(q, charge, partial_modulus) != target % partial_modulus:
                charge += 2**bit
        assert pow(q, charge, modulus) == target
        admissible.add(charge)
    assert len(admissible) == len(products)
    print(q, height, charge_modulus, len(admissible), min(j or charge_modulus for j in admissible))
