"""Reproduce and test the constants in openai-dec15.md.

This checks numerical transcription and the 31 known sample progressions. It
does not check the OpenAI manuscript or mechanise the written deduction.
"""

from decimal import Decimal, getcontext
import csv
import math
from pathlib import Path

getcontext().prec = 60
two = Decimal(2)
three = Decimal(3)
five = Decimal(5)

b_star = Decimal(1) + (five / Decimal(8)).sqrt()
R = Decimal(8) * b_star / three - Decimal(1) / b_star
b0 = three.sqrt()
Y0 = two - two / b0
R0 = Decimal(8) * b0 / three - Decimal(1) / b0
A0 = Y0 - R0 / Decimal(6)
Y = two - two / b_star

chi = five / three - (five / two).sqrt()
kappa = two * A0 / R
lam = Decimal(1) - two * Y / R
beta = three * chi / five
c0 = (two / Decimal(2345)) ** (three / five)
t_exponent = Decimal("3.09") * three * kappa / five
e_exponent = Decimal("1.801") * three * kappa / five
p_exponent = three * lam / five
prime_power_slope = beta + e_exponent
prime_power_intercept = t_exponent - three * e_exponent

print(f"chi                    = {chi}")
print(f"kappa                  = {kappa}")
print(f"lambda                 = {lam}")
print(f"beta                    = {beta}")
print(f"c0                      = {c0}")
print(f"T exponent              = {t_exponent}")
print(f"E exponent              = {e_exponent}")
print(f"P exponent              = {p_exponent}")
print(f"prime-power slope       = {prime_power_slope}")
print(f"prime-power intercept   = {prime_power_intercept}")

assert Decimal("0.014405") < c0 < Decimal("0.014406")
assert Decimal("0.151018") < t_exponent < Decimal("0.151020")
assert Decimal("0.088020") < e_exponent < Decimal("0.088022")
assert Decimal("0.348682") < p_exponent < Decimal("0.348684")
assert Decimal("0.139337") < prime_power_slope < Decimal("0.139339")
assert Decimal("-0.113046") < prime_power_intercept < Decimal("-0.113043")


def simple_prime_product(value, sympy):
    return math.prod(
        prime
        for prime, exponent in sympy.factorint(value).items()
        if exponent == 1
    )


sample_file = Path(__file__).with_name("triples.csv")
if sample_file.exists():
    import sympy

    largest_ratio = 0.0
    largest_row = None
    with sample_file.open(newline="") as handle:
        for row in csv.reader(handle):
            a, n, c, d = map(int, row)
            assert a + c == 2 * n and n - a == d
            g = math.gcd(n, d)
            N, D = n // g, d // g
            n_factors = sympy.factorint(N)
            simple = math.prod(
                p for p, exponent in n_factors.items() if exponent == 1
            )
            triple = math.prod(
                p for p, exponent in n_factors.items() if exponent >= 3
            )
            excess = math.prod(
                p ** (exponent - 3)
                for p, exponent in n_factors.items()
                if exponent >= 4
            )
            U = (
                simple_prime_product(N - D, sympy)
                * simple_prime_product(N, sympy)
                * simple_prime_product(N + D, sympy)
            )
            lower = (
                float(c0)
                * N ** float(beta)
                * triple ** float(t_exponent)
                * excess ** float(e_exponent)
                * simple ** float(p_exponent)
                / U ** (3 / 5)
            )
            ratio = lower / D
            if ratio > largest_ratio:
                largest_ratio = ratio
                largest_row = row
    print(f"largest sample lower/D = {largest_ratio} at {largest_row}")
    assert largest_ratio < 1
