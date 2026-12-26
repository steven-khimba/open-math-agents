"""Exact controls for five simple odd primes in a unitary perfect number."""

from fractions import Fraction as F
from math import gcd, isqrt


from check_four_simple import primes, factor

def R(p):
    return F(p * (p + 1), p * p + 1)


def product(values):
    result = F(1)
    for value in values:
        result *= value
    return result


def v2(n):
    return (n & -n).bit_length() - 1


def target(a):
    return F(333, 106) ** 2 / (6 * (1 + F(1, 2**a)))


def residual_target(q, a):
    return F(133 * q * 2**a, 128 * (q + 1) * (2**a + 1))


def residual_upper(q, cutoff=100_000):
    """Outward-rounded product for repeated rows avoiding 3 and 5."""
    scale = 10**18
    value = scale
    for p in [13] + primes(cutoff):
        if p < 11 or p in (19, q):
            continue
        exponent = next(
            e for e in (2, 3, 4) if gcd(pow(p, e) + 1, 15) == 1
        )
        power = p**exponent
        value += (value + power - 1) // power
    # Every remaining exponent is at least two. The inverse-square
    # integer tail telescopes and dominates the prime tail.
    return F(value, scale) * F(cutoff + 1, cutoff)


def check():
    # a=10 is the weakest level used below.  Every abundance target
    # and residual target is increasing in a, so the comparisons then
    # hold uniformly for a >= 10.
    threshold = target(10)

    # If 3 or 5 is absent, monotonicity already gives too little.
    assert product(R(p) for p in (5, 7, 11, 13, 17)) < threshold
    assert product(R(p) for p in (3, 7, 11, 13, 17)) < threshold

    # Once 3 and 5 occur, 5+1 supplies the sole copy of 3. Every
    # further simple prime is therefore 1 modulo 3. If 7 were absent,
    # the three largest remaining factors are 13, 19 and 31.
    assert product(R(p) for p in (3, 5, 13, 19, 31)) < threshold
    # With 7 present, either the next prime is 13, or it is at least 19.
    # In the latter case the fifth prime is bounded, and a second prime
    # at least 31 would give too little.
    assert product(R(p) for p in (3, 5, 7, 31, 37)) < threshold
    base = product(R(p) for p in (3, 5, 7, 19))
    assert base * R(104) > threshold and base * R(105) < threshold

    # The unique copy of 5 is already supplied by 19+1. Enumerating
    # primes q in (19,104] with q=1 mod 3 and q != -1 mod 5 gives eight.
    exceptional = [
        q
        for q in primes(104)
        if q > 19 and q % 3 == 1 and q % 5 != 4
    ]
    assert exceptional == [31, 37, 43, 61, 67, 73, 97, 103]
    assert all(base * R(q) > threshold for q in exceptional)

    # In the branch containing 3,5,7,13, a fifth simple prime q leaves
    # residual abundance 65q 2^a/[64(q+1)(2^a+1)] > 1. This forces
    # q > 64(2^a+1)/(2^a-64), hence q>=67 for a>=10.
    assert F(65 * 61 * 2**16, 64 * 62 * (2**16 + 1)) < 1
    assert F(65 * 67 * 2**16, 64 * 68 * (2**16 + 1)) > 1

    assert 97+1 == 2*7**2
    # Six exceptional cores have too much required residual abundance
    # even in the relaxed product over all permitted repeated rows.
    for q in (43, 61, 67, 73, 97, 103):
        upper = residual_upper(q)
        assert upper < residual_target(q, 10)

    # For q=31 and 37 the same product test forces 11^2. Raising its
    # exponent by one is already below the required abundance.
    for q in (31, 37):
        upper = residual_upper(q)
        raised = upper / (1 + F(1, 11**2)) * (1 + F(1, 11**3))
        assert raised < residual_target(q, 10)

    # In the exceptional branch the fixed rows at 5 and 19 already
    # supply the unique copies of 3 and 5.  Avoiding those primes in
    # 2^a+1 forces 4|a.  None of the still-unpaid simple targets can
    # then come from the binary row.
    for a in range(4, 4 * 3 * 5 * 9 + 1, 4):
        assert (2**a + 1) % 3 and (2**a + 1) % 5
        assert (2**a + 1) % 7 and (2**a + 1) % 31
        assert (2**a + 1) % 19 and (2**a + 1) % 37

    assert all((2**a+1) % 3 == 0 or (2**a+1) % 5 == 0
               for a in range(1, 5) if a % 4)
    # 11^2 forces the repeated base 61.  The dyadic residual budgets
    # then sharpen the starting values of a in the two exceptions.
    assert 11**2 + 1 == 2 * 61
    assert 16 - 7 - v2(31 + 1) == 4
    assert 12 - 7 - v2(37 + 1) == 4

    # Both remaining exceptional cores overshoot or undershoot.
    assert factor(11) > F(133*31, 128*32)
    assert factor(11)*factor(17) > F(133*37, 128*38)
    assert (17**3+1) % 3 == 0
    raised17 = residual_upper(37)*factor(17, 4)/factor(17)
    assert raised17 < F(10101,10000) < residual_target(37, 10)
    print("Five-simple-prime controls verified. No exceptional cores remain.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
