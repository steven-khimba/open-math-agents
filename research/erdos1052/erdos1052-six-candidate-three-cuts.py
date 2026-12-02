"""Check joint outside valuations for all three repeated forests in the fixed-z branch."""

from fractions import Fraction
from functools import cache
from pathlib import Path
from runpy import run_path


PAIR = run_path(str(Path(__file__).with_name('erdos1052-six-candidate-joint-cuts.py')))
BINARY = run_path(str(Path(__file__).with_name('erdos1052-six-candidate-binary-budget.py')))
Z, R = PAIR['Z'], PAIR['R']
GAIN, COST = PAIR['gain'], PAIR['dyadic_cost']
LIMIT = 84
EXPECTED = {
    15391: (26, 75),
    15619: (18, 71),
    16651: (20, 85),
    17029: (13, 85),
    17839: (19, 64),
    18121: (24, 85),
}


def known_groups(w):
    groups = list(PAIR['GROUPS'])
    if w != 15391:
        groups[3] = (7933, 63463)
    groups.append((2*w - 1,) if w == 15391 else (2*w - 1, 4*w - 3))
    if w == 17839:
        groups.append((142711,))
    return groups


def valuation(value, prime):
    count = 0
    while value % prime == 0:
        count += 1
        value //= prime
    return count


def packages(root, others, groups):
    for mask in range(1 << len(groups)):
        present = sum((g for bit, g in enumerate(groups) if mask & (1 << bit)), ())
        if root == R:
            present += (31,)
        known_cost = (7 if root == R else 1) + sum(map(COST, present))
        # Its simple supplier is above two billion and outside the named groups.
        known_cost += 63463 in present
        supplies = tuple(sum(valuation(q + 1, other) for q in present) for other in others)
        yield mask, GAIN(present), known_cost, supplies


def options(root, first, second, deficit, cap, rows):
    denominator = root**deficit
    found = []
    power_first, exponent_first = 1, 0
    while power_first < denominator:
        power_second, exponent_second = 1, 0
        while power_first * power_second < denominator:
            odd_part = power_first * power_second
            cost = max(1, denominator.bit_length() - odd_part.bit_length())
            if (odd_part << cost) <= denominator:
                cost += 1
            ratio = Fraction(odd_part << cost, denominator)
            for mask, known, minimum, (need_first, need_second) in rows:
                if (cost >= minimum and exponent_first >= need_first and exponent_second >= need_second
                        and known < ratio < cap * known):
                    found.append((mask, exponent_first, exponent_second, ratio / known))
            power_second *= second
            exponent_second += 1
        power_first *= first
        exponent_first += 1
    return found


def compatible(left, right, third, cap, j_z, j_w, j_r, indirect):
    maximum_cross = j_z + j_w + j_r - 1 - indirect
    for mask_z, zr, zw, gain_z in left:
        if zw > j_w or zr > j_r:
            continue
        for mask_w, wr, wz, gain_w in right:
            if mask_z & mask_w or zr + wr > j_r or wz >= j_z or gain_z * gain_w >= cap:
                continue
            for mask_r, rz, rw, gain_r in third:
                if (not mask_r & (mask_z | mask_w) and wz + rz < j_z and zw + rw <= j_w
                        and zr + zw + wr + wz + rz + rw <= maximum_cross
                        and gain_z * gain_w * gain_r < cap):
                    return True
    return False


def minimum_total(w, min_z, min_w, min_pair, indirect):
    groups = known_groups(w)
    cap = 2 / GAIN((31, *sum(groups, ())))
    rows_z = list(packages(Z, (R, w), groups))
    rows_w = list(packages(w, (R, Z), groups))
    rows_r = list(packages(R, (Z, w), groups))

    @cache
    def cut_z(j):
        return options(Z, R, w, j, cap, rows_z)

    @cache
    def cut_w(j):
        return options(w, R, Z, j, cap, rows_w)

    @cache
    def cut_r(j):
        return options(R, Z, w, j, cap, rows_r)

    min_r = next(j for j in range(1, LIMIT + 1) if cut_r(j))
    for total in range(min_pair + min_r, LIMIT + 1):
        for j_z in range(min_z, total - min_w - min_r + 1):
            left = cut_z(j_z)
            if not left:
                continue
            for j_w in range(max(min_w, min_pair - j_z), total - j_z - min_r + 1):
                j_r = total - j_z - j_w
                if compatible(left, cut_w(j_w), cut_r(j_r), cap, j_z, j_w, j_r, indirect):
                    return min_r, total, (j_z, j_w, j_r)
    return min_r, LIMIT + 1, None


def verify():
    BINARY['verify']()
    assert COST(R) == 7 and COST(31) == 5
    assert 63463+1 == 8*7933 and 142711+1 == 8*17839
    for w, (min_z, min_w, min_pair) in PAIR['EXPECTED'].items():
        assert (4*w - 3) + 1 == 2*(2*w - 1)
        min_r, total, witness = minimum_total(w, min_z, min_w, min_pair, BINARY['EXPECTED'][w][0])
        assert (min_r, total) == EXPECTED[w]
        print(f'{w}: 3967 alone >= {min_r}, joint total >= {total}, arithmetic witness {witness}', flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without Python optimisation.')
    verify()
