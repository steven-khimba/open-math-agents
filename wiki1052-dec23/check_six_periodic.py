"""Finite residue checks following the Dorais–Klyve bound."""

from itertools import product
from math import gcd

from sympy import factorint, isprime


def check():
    for q in (1093, 3511):
        assert isprime(q)
        assert pow(2, q - 1, q**2) == 1 and pow(2, q - 1, q**3) != 1
        print(q, "minus one factors", factorint(q - 1))
    mersennes = [2**j - 1 for j in range(3, 53) if isprime(2**j - 1)]
    count = worst = 0
    for a, b, c in product((1, 1093), (1, 7), (1, 13)):
        n = 5 * 3511 * a * b * c
        for m in [1, *mersennes]:
            if gcd(m, n) != 1:
                continue
            x = m
            while x < 2**260:
                count += 1
                y = x
                for i in range(500):
                    z = y + n
                    cost = (z & -z).bit_length() - 1
                    if cost % 2 == 0:
                        worst = max(worst, i + 1)
                        break
                    y = z >> cost
                else:
                    raise AssertionError((n, m, x))
                if m == 1:
                    break
                x *= m
    print("Mersenne list", mersennes)
    print("pairs", count, "latest even step", worst)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
