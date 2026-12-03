"""Check the first two inherited gain packets in the height-one branch."""

from fractions import Fraction


MAX_CHARGE = 555
DELTA = Fraction(1, 2**760)


def normalized_gain(j):
    power = 5**j
    return Fraction(power, 1 << (power.bit_length() - 1))


gains = [normalized_gain(j) for j in range(MAX_CHARGE + 1)]
assert min(gains[1:]) > 1 + DELTA
assert max(gains[1:]) < 2 * (1 - DELTA)
assert 2 / (1 + DELTA) > Fraction(313, 160)
assert 1 / (1 - DELTA) < Fraction(4, 3)
cheapest_pair = Fraction(4)
excluded = []
for charge in range(1, MAX_CHARGE + 1):
    for first in range(1, charge // 2 + 1):
        cheapest_pair = min(cheapest_pair, gains[first] * gains[charge - first])
    if cheapest_pair > gains[charge] * (1 + DELTA)**2:
        excluded.append(charge)
assert excluded == [1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 87, 146]
assert all(gains[w] < Fraction(4, 3) for w in excluded)
assert 2 / gains[15] < Fraction(4, 3)
print('Excluded binary charges at every height:', excluded)
