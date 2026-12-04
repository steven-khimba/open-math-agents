"""Exact abundance bounds for the four-simple-odd-components phase."""

from fractions import Fraction as Q
from math import isqrt, prod


def prime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))


def check_pi_bound():
    def partial(inverse, count):
        return sum((Q((-1)**j, (2*j+1)*inverse**(2*j+1)) for j in range(count)), Q(0))

    return Q(31415926535, 10**10) < 16 * partial(5, 12) - 4 * partial(239, 5)


def U(simple):
    return 12 * prod(Q(p*(p+1), p*p+1) for p in simple) / Q(31415926535, 10**10)**2


def corrections(saturated, limit, skip=(), no_square=()):
    factors = []
    for p in range(11, limit + 1, 2):
        if p in (13, *skip) or not prime(p):
            continue
        if p not in no_square and all((p*p+1) % q for q in saturated):
            continue
        exponent = 3 if all((p**3+1) % q for q in saturated) else 4
        factors.append((p, exponent))
    return factors


def corrected(simple, factors, min_a):
    # Multiply numerators/denominators separately to avoid repeated big gcds.
    raw = (1 + Q(1, 2**min_a)) * U(simple)
    terms = [(p**e+1, p**(e-2)*(p*p+1)) for p, e in factors]
    return Q(raw.numerator * prod(num for num, _ in terms), raw.denominator * prod(den for _, den in terms))


assert check_pi_bound()  # Machin's identity + alternating series.
assert Q(33,32)*U((3,5,7)) < 2                # a>=5, <=3 simple
assert Q(9,8)*U((5,7,11)) < 2                # a=3, 3 repeated
assert Q(17,16)*U((3,5,11)) < 2              # a=4, last alternative
assert Q(257,256)*U((3,5,11,13)) < 2         # a>=8, alternatives to {3,5,7,11 or13}
assert Q(257,256)*U((3,5,7,17)) < 2
H = (3,5,7,13)
assert corrected(H, [(11,4),(23,4)], 11) < 2  # 11 not square; at least one of 17 and23 not square

# Removed 11: it is already known to be exactly squared. Existing simple
# successors saturate 3 and 7. When a=2 mod4, the seed saturates 5.
factors = corrections((3,5,7), 113, skip=(11,), no_square=(31,))
upper = corrected(H, factors, 14)
assert upper < 2
print('31 exactly squared', len(factors), float(upper), factors)

# 31^2+1 = 2*13*37, so no other successor or seed can supply 13.
assert 31**2+1 == 2*13*37
for p, cutoff in [(29,103),(41,197)]:
    factors = corrections((3,5,7,13), cutoff, skip=(11,31), no_square=(p,))
    upper = corrected(H, factors, 14)
    assert upper < 2
    print(f'{p} exactly squared', len(factors),float(upper),factors)

# 41^2+1 = 2*29^2, so 29 is also saturated.
assert 41**2+1 == 2*29**2
factors = corrections((3,5,7,13,29), 20000, skip=(11,31,41))
upper = corrected(H, factors, 22)
assert upper < 2
print('contradiction for a>=22, a=2 mod4', len(factors),float(upper))
# Remaining possible a in this phase below 22 have the wrong seed budget.
assert (2**14+1) % 29 == 0  # 41^2 already pays both copies of 29.
assert (2**18+1) % 13 == 0  # 31^2 already pays the only copy of 13.

# In the remaining phase, temporarily treat 5 and 13 as saturated.
# Then compensate for their at most two suppliers.
for p in range(17, 109, 2):
    if not prime(p):
        continue
    for e in range(2, 8):
        if e == 2 and p in (17, 23, 31):
            continue
        x = p**e
        if x < 37**2:
            assert (x + 1) % 5 or any((x + 1) % q == 0 for q in (3, 7))
        if x < 109**2:
            assert (x + 1) % 13 or any((x + 1) % q == 0 for q in (3, 5, 7))
upper = corrected(H, corrections(H, 500, skip=(11,)), 16)
upper *= (1 + Q(1, 37**2)) * (1 + Q(1, 109**2))
assert upper < 2
print("Remaining phase requires at least one of 17^2, 23^2, 31^2:", float(upper))

# For a >= 20 divisible by four, the seed pays neither 5 nor 13.
# If neither small 5-supplier occurs, 31^2 supplies and saturates 13.
# A 5-supplier of value >= 100000 can be removed from the bounded
# product and reinserted with the following abundance allowance.
supplier_limit = 100000
allowance = 1 + Q(1, supplier_limit)
for p in (29, 41):
    factors = corrections(H, 500, skip=(11, 31), no_square=(p,))
    assert corrected(H, factors, 20) * allowance < 2
assert 41**2 + 1 == 2 * 29**2


def rounded_supplier_upper(saturated, skip):
    """Round all upper bounds upwards using integer arithmetic."""
    scale = 10**24
    initial = scale * (1 + Q(1, 2**20)) * U(H) * allowance
    bound = -(-initial.numerator // initial.denominator)
    for p, exponent in corrections(saturated, supplier_limit, skip=skip):
        numerator = p**exponent + 1
        denominator = p**(exponent - 2) * (p*p + 1)
        bound = -(-(bound * numerator) // denominator)
    return Q(bound, scale)


saturated = (*H, 29)
upper = rounded_supplier_upper(saturated, skip=(11, 31, 41))
for p, exponent, next_exponent in [(17, 4, 8), (89, 2, 4), (149, 2, 4), (251, 2, 4)]:
    assert all((p**exponent + 1) % q for q in saturated)
    assert all(
        any((p**e + 1) % q == 0 for q in saturated)
        for e in range(2, next_exponent) if e != exponent
    )
    assert upper * (1 + Q(1, p**next_exponent)) / (1 + Q(1, p**exponent)) < 2

# These are exactly the four allowed payments into 17^4.
assert 89**2 + 1 == 2 * 17 * 233
assert 149**2 + 1 == 2 * 17 * 653
assert 251**2 + 1 == 2 * 17**2 * 109
upper = rounded_supplier_upper((*saturated, 17), skip=(11, 31, 41, 89, 149, 251))
assert upper < 2

supplier_bases = []
for p in range(17, isqrt(supplier_limit - 1) + 1, 2):
    if not prime(p):
        continue
    exponent, row = 2, p*p
    while row < supplier_limit:
        if (row + 1) % 5 == 0 and (row + 1) % 25 and all((row + 1) % q for q in (3, 7)):
            # 13 is also saturated whenever 17^2 and 23^2 are absent.
            if (row + 1) % 13 or (p, exponent) in ((17, 2), (23, 2)):
                assert exponent == 2
                supplier_bases.append(p)
        row *= p
        exponent += 1
assert supplier_bases == [17, 23, 37, 53, 67, 97, 103, 113, 127, 137, 163, 167, 173,
                          197, 223, 227, 233, 263, 277, 283, 313]
print("21 square bases for the unique supplier to 5:", supplier_bases)

# At a=18 with exactly one more simple prime beyond H, absence of 11^2
# requires that extra prime to be below 127.
upper = corrected(H, corrections(H, 20000), 18)
assert upper * (1 + Q(1, 127)) * (1 + Q(1, 11**4)) / (1 + Q(1, 11**2)) < 2
assert [
    p for p in range(65, 127)
    if prime(p) and all((p + 1) % q for q in H)
] == [67, 73]
print("At a=18 a fifth simple prime below 127 must be 67 or 73; otherwise 11 is squared.")
