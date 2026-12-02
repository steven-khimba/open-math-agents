"""Check joint z- and w-forest valuation bounds for the six-candidate case."""

from fractions import Fraction
from math import prod


Z = 167772161
R = 3967
GROUPS = ((3, 5, 19, 607, 19423), (7, 223), (8191, 16381), (7933,))
EXPECTED = {
    15391: (10, 13, 32),
    15619: (14, 11, 31),
    16651: (6, 24, 36),
    17029: (6, 22, 33),
    17839: (14, 18, 36),
    18121: (9, 20, 45),
}


def gain(primes):
    return prod(Fraction(p + 1, p) for p in primes)


def dyadic_cost(p):
    value = p + 1
    return (value & -value).bit_length() - 1


def packages():
    outside_cap = 2 / gain((31, *sum(GROUPS, ())))
    rows = []
    for mask in range(1 << len(GROUPS)):
        present = sum((g for bit, g in enumerate(GROUPS) if mask & (1 << bit)), ())
        rows.append((mask, gain(present), 1 + sum(map(dyadic_cost, present)), 7933 in present))
    return outside_cap, rows


def options(root, target, deficit, cap, rows):
    denominator = root**deficit
    power_r = 1
    exponent_r = 0
    accepted = set()
    while power_r < denominator:
        power_target = 1
        exponent_target = 0
        while power_r * power_target < denominator:
            odd_part = power_r * power_target
            cost = max(1, denominator.bit_length() - odd_part.bit_length())
            if (odd_part << cost) <= denominator:
                cost += 1
            ratio = Fraction(odd_part << cost, denominator)
            if ratio < 2:
                for mask, known, min_cost, needs_r in rows:
                    if cost >= min_cost and exponent_r >= needs_r and known < ratio < cap * known:
                        accepted.add((mask, exponent_target, ratio / known))
            power_target *= target
            exponent_target += 1
        power_r *= R
        exponent_r += 1
    return accepted


def compatible(left, right, j_z, j_w, cap):
    for mask_z, copies_w, gain_z in left:
        for mask_w, copies_z, gain_w in right:
            if not (mask_z & mask_w) and copies_w <= j_w and copies_z < j_z and gain_z * gain_w < cap:
                return True
    return False


def verify():
    cap, rows = packages()
    for w, (min_j_z, min_j_w, min_total) in EXPECTED.items():
        left = {j: options(Z, w, j, cap, rows) for j in range(1, min_total - min_j_w + 1)}
        right = {j: options(w, Z, j, cap, rows) for j in range(1, min_total - min_j_z + 1)}
        assert min(j for j in left if left[j]) == min_j_z
        assert min(j for j in right if right[j]) == min_j_w
        totals = [j_z + j_w for j_z, z_options in left.items() for j_w, w_options in right.items()
                  if j_z + j_w <= min_total and compatible(z_options, w_options, j_z, j_w, cap)]
        assert min(totals) == min_total
        print(f'{w}: separate total >= {min_j_z + min_j_w}, joint total >= {min_total}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimisation.')
    verify()
