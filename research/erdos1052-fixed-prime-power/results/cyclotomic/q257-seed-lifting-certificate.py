"""Certify the inherited root that excludes 257 from the odd multiplier."""

from math import gcd, prod

ROOT = 346637541139803649
CERTIFICATES = {
    3: (2, {2: 1}),
    5: (2, {2: 2}),
    7: (3, {2: 1, 3: 1}),
    11: (2, {2: 1, 5: 1}),
    13: (2, {2: 2, 3: 1}),
    23: (5, {2: 1, 11: 1}),
    53: (2, {2: 2, 13: 1}),
    73: (5, {2: 3, 3: 2}),
    107: (2, {2: 1, 53: 1}),
    257: (3, {2: 8}),
    277: (5, {2: 2, 3: 1, 23: 1}),
    3221: (10, {2: 2, 5: 1, 7: 1, 23: 1}),
    121327: (3, {2: 1, 3: 1, 73: 1, 277: 1}),
    ROOT: (17, {2: 9, 3: 2, 7: 1, 107: 1, 257: 1, 3221: 1, 121327: 1}),
}


def verify():
    certified = {2}
    for number, (witness, factors) in CERTIFICATES.items():
        assert set(factors) <= certified
        assert prod(prime**exponent for prime, exponent in factors.items()) == number - 1
        assert pow(witness, number-1, number) == 1
        assert all(gcd(pow(witness, (number-1)//prime, number)-1, number) == 1
                   for prime in factors)
        # An element of order n - 1 forces phi(n) >= n - 1, so n is prime.
        certified.add(number)
    assert pow(2, 8*257, ROOT) == ROOT-1
    assert (ROOT+1) % 25 == 0
    assert (ROOT+1) % 125 != 0
    print(f"Verified inherited prime {ROOT}, demanding exactly two copies of 5")


if __name__ == '__main__':
    verify()
