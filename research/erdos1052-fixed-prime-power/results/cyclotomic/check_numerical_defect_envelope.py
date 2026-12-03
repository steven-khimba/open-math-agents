from fractions import Fraction


def ceil(number):
    return -(-number.numerator // number.denominator)


def marks(mantissa, first, stop):
    return [
        (exponent, label)
        for exponent in range(first, stop + 1)
        if (label := ceil(2 ** exponent * mantissa)) % 2
    ]


first = Fraction(37, 50)
second = Fraction(32, 37)
target = first * second
assert target == Fraction(16, 25)
ray_one = marks(first, 2, 128)
ray_two = marks(second, 3, 128)
assert ray_one[0] == (2, 3) and ray_two[0] == (3, 7)
labels = [label for _, label in ray_one + ray_two]
assert len(set(labels)) == len(labels)

for ray in [ray_one, ray_two]:
    gain = Fraction(1)
    for index, (exponent, label) in enumerate(ray):
        if index:
            previous_exponent, previous_label = ray[index - 1]
            assert label + 1 == 2 ** (exponent - previous_exponent) * previous_label
        gain *= Fraction(label + 1, label)
        assert gain == Fraction(2 ** exponent, label)

cases = 0
for n, p in ray_one:
    for m, q in ray_two:
        error_one = p - 2 ** n * first
        error_two = q - 2 ** m * second
        assert Fraction(1, 25) <= error_one < 1
        assert Fraction(1, 37) <= error_two < 1
        defect = p * q - target * 2 ** (n + m)
        assert defect == first * 2 ** n * error_two + second * 2 ** m * error_one + error_one * error_two
        assert defect >= min(first / 37, second / 25) * 2 ** max(n, m)
        cases += 1

print(f"{len(labels)} distinct odd labels and {cases} two-ray cut defects verified")
