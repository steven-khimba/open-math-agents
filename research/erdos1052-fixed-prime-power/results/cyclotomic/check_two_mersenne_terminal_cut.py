"""Replay the normalized deficit congruences for pairs of terminals."""

from math import isqrt


def prime(value):
    return value > 1 and all(value % p for p in range(2, isqrt(value) + 1))


def check_pair(k, ell, q1, q2):
    p = q1 * 2**k - 1
    r = q2 * 2**ell - 1
    assert p != r and prime(p) and prime(r)
    cases = strengthened = 0
    for c in (1, 3, 5, 17, 81):
        for b in range(1, 4 * ell + 1):
            s = (-b) % ell
            u = (b + s) // ell
            d = (-c * pow(2, b, p * r)) % (p * r) or p * r
            scaled = 2**s * q2**u * d + c
            assert scaled % r == 0
            m = scaled // r
            carry = c * sum(q1**(u - 1 - j) * q2**j * 2**(j*(ell - k)) for j in range(u))
            assert (q1**(u - 1) * m + carry) % p == 0
            if 2 * carry <= p:
                assert 2 * q1**(u - 1) * q2**u * 2**s * d >= p * r - 2 * c * q1**(u - 1)
                strengthened += 1
            cases += 1
    return cases, strengthened


def main():
    terminals = [(k, q) for k in range(3, 20) for q in (1, 3, 9, 27) if prime(q * 2**k - 1)]
    cases = strengthened = 0
    for k, q1 in terminals:
        for ell, q2 in terminals:
            if k < ell:
                count, strong = check_pair(k, ell, q1, q2)
                cases += count
                strengthened += strong
    weights = 0
    for k in range(3, 16):
        modulus = 2**k - 1
        for c in range(1, 16):
            for b in range(2*k):
                n = c * 2**b + 2**(3*k - b)
                d = -n % modulus or modulus
                assert (d + n) % modulus == 0
                assert bin(d).count("1") + bin(n).count("1") >= k
                weights += 1
    print(f"{cases} exact two-terminal congruences, {strengthened} product lower bounds")
    print(f"{weights} negative sparse residue weight checks")


if __name__ == "__main__":
    main()
