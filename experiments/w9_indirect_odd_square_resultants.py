"""Exclude ten square exponents in the saturated odd indirect width-nine case."""
from math import prod
from subprocess import check_output

from sympy import Poly, cyclotomic_poly, gcd, isprime, resultant, symbols


FACTORS = {
    3: {2: 6, 3: 2},
    5: {2: 8, 3: 2, 5: 6},
    7: {2: 24, 7: 6, 17: 2},
    11: {2: 30, 3: 6, 11: 10, 31: 2, 71: 2, 4931: 2},
    13: {2: 24, 7: 2, 13: 14, 97: 2, 853: 2, 2521: 2, 67033: 2},
    17: {2: 32, 3: 4, 5: 2, 17: 16, 197: 2, 257: 2, 577: 2,
         4241: 2, 78929: 2, 104417: 2, 1295137: 2},
    19: {2: 54, 3: 6, 5: 2, 11: 4, 19: 18, 31: 2, 59: 2, 379: 2,
         1021: 2, 3169: 2, 25219: 2, 110881: 2, 407700361: 2},
    23: {2: 88, 3: 2, 17: 2, 23: 22, 89: 4, 683: 2, 1153: 2,
         51503: 2, 174659: 2, 344543: 2, 1122529: 2, 1763952284788247137: 2},
    29: {2: 56, 3: 2, 5: 12, 29: 30, 43: 2, 113: 2, 127: 2, 269: 2,
         281: 2, 521: 2, 1201: 2, 1709: 2, 4019: 2, 12671: 2, 261241: 2,
         335609: 2, 376853: 2, 426469: 2, 62428801: 2, 4900538189: 2,
         2271302630250351009841229: 2},
    31: {2: 180, 7: 2, 31: 32, 151: 2, 191: 2, 193: 2, 607: 4, 1951: 2,
         4831: 2, 9601: 2, 17921: 2, 665857: 2, 859361: 2, 24345939120961: 2,
         264955929387841: 2, 38896066133583459880130881: 2},
}


def prime(n):
    if n < 2**64:
        return isprime(n)
    verdict = check_output(
        ["gp", "-q", "-f"], input=f"print(isprime({n})); quit\n", text=True,
    )
    return verdict.strip() == "1"


def mersenne_prime(n):
    return n >= 3 and n & (n + 1) == 0 and prime(n)


def main():
    x = symbols("x")
    remaining = []
    for r, factors in FACTORS.items():
        first = cyclotomic_poly(2 * r, x) + 1
        second = (x + 2)**r + x
        assert abs(resultant(first, second, x)) == prod(
            q**v for q, v in factors.items()
        )
        for q in factors:
            assert prime(q)
            if q <= 3:
                continue
            common = gcd(Poly(first, x, modulus=q), Poly(second, x, modulus=q))
            for factor, _ in common.factor_list()[1]:
                if factor.degree() != 1:
                    continue
                a, b = map(int, factor.all_coeffs())
                p = -b * pow(a, -1, q) % q
                if p < 3 or not prime(p):
                    continue
                baseline = (p + 1) // ((p + 1) & -(p + 1))
                if mersenne_prime(baseline):
                    remaining.append((r, p, q))
    assert remaining == [(7, 5, 17), (23, 5, 17)]
    # At (p,q)=(5,17), every odd exponent at q would require q Mersenne.
    # An even exponent must be a power of two by the singleton-order bound.
    # Its lowest layer q^2+1 already contains the forbidden recipient 29.
    assert not mersenne_prime(17) and 17**2 + 1 == 2 * 5 * 29
    print("Saturated indirect least exponent r² excluded for r=3,5,7,11,13,17,19,23,29,31.")


if __name__ == "__main__":
    main()
