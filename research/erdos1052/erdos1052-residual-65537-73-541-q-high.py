"""Exclude a transfer exponent divisible by 32 after 73/541."""

from collections import Counter
from fractions import Fraction
from math import ceil, floor, gcd, prod
from pathlib import Path
from runpy import run_path


PREFIX = (3, 5, 7, 13, 73, 541)
TRANSFER = 65537


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python -O to check the certificate.')
    directory = Path(__file__).parent
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    six = run_path(str(directory / 'erdos1052-residual-65537-73-541-six.py'))
    six['verify'](541)
    factor = binary['factor_counts']

    def abundance(value):
        return Fraction(value + 1, value)

    target = Fraction(1 << 17, TRANSFER) / prod(map(abundance, PREFIX))
    low = ceil(1 / (target - 1))
    saturated = 3 * 7
    supplied = Counter({TRANSFER: 1})
    for w in PREFIX:
        assert factor(w) == {w: 1}
        supplied.update({p: e for p, e in factor(w + 1).items() if p != 2})
    assert supplied == {3: 1, 7: 1, 37: 1, 271: 1, TRANSFER: 1}
    assert 8 == 17 - sum(binary['twos'](w + 1) for w in PREFIX)
    assert low == 27357 and 37**2 < low and 271 < low
    assert binary['twos'](271 + 1) > 1

    # With k ordered components left and remaining abundance A, the next
    # value is at most k*A/(A-1). The positive numerator of A-1 in the
    # unreduced ratio is an integer.
    numerator, denominator = target.as_integer_ratio()
    ordered_caps = [8 * numerator // (numerator - denominator)]
    for count in range(7, 0, -1):
        ordered_caps.append(count * numerator * prod(ordered_caps))
    assert TRANSFER**198 <= ordered_caps[-1] < TRANSFER**199
    assert ordered_caps[-2] < TRANSFER**100
    compulsory = {*PREFIX, 37, 271, TRANSFER}

    # Exponents of valuation six inherit these five primes and the
    # disjoint remaining factor. Only five optional slots exist.
    roots = (641, 2689, 21377, 6700417, 208289537)
    assert all(factor(p) == {p: 1} and p not in compulsory for p in roots)
    cofactor, remainder = divmod(TRANSFER**64 + 1, 2 * prod(roots))
    assert not remainder and cofactor > 1
    assert gcd(cofactor, 2 * prod(roots) * prod(compulsory)) == 1

    # Divisibility by 128 therefore fixes the exponent and makes q last.
    q_power = TRANSFER**128

    recipient = 14_379_237_889
    assert factor(recipient) == {recipient: 1}
    known = compulsory | {recipient}
    quotient, remainder = divmod(q_power + 1, 2 * recipient)
    assert not remainder and gcd(quotient, 2 * prod(known)) == 1
    assert gcd(q_power + 1, prod(known - {recipient})) == 1
    heavy = TRANSFER**8
    # The named recipient takes one of the five optional slots.
    # The quotient requires two further recipients above this heavy
    # threshold, since all four lie below the penultimate cap.
    assert ordered_caps[-2] > heavy
    assert quotient > ordered_caps[-2] * heavy**3
    cap_128 = abundance(q_power) * abundance(recipient) * abundance(heavy)**2
    known_128 = known

    # Valuation five inherits the two named primes and a disjoint quotient.
    # The latter must occupy at most three slots, so one is above q^9.
    q_power = TRANSFER**32
    roots = (1409, 194843724289)
    assert all(factor(p) == {p: 1} and p not in compulsory for p in roots)
    quotient, remainder = divmod(q_power + 1, 2 * prod(roots))
    assert not remainder and gcd(quotient, 2 * prod(roots) * prod(compulsory)) == 1
    heavy = TRANSFER**9
    assert quotient > heavy**3
    known_32 = compulsory | set(roots)
    cap_32 = abundance(q_power) * abundance(roots[1]) * abundance(heavy)
    small = roots[0]
    assert small < low and small % 3 == 2
    square = small**2
    assert cap_32 * abundance(square) >= cap_128
    q_cap = cap_32 * abundance(square)

    # All transfer recipients are 1 modulo 64 by multiplicative order.
    # Only two optional slots can take fresh recipients of any other class.
    for exponent, roots in ((3, (19, 31, 43)), (9, (19, 31, 43))):
        assert (37**exponent + 1) % (2 * prod(roots)) == 0
        assert all(factor(p) == {p: 1} and p not in (known_32 | known_128) and p % 64 != 1 for p in roots)
    for exponent, roots in (
        (4, (89, 10529)),
        (5, (19, 1824841)),
        (6, (137, 144061)),
        (7, (19, 2498207293)),
        (8, (17, 103308219233)),
    ):
        assert (37**exponent + 1) % (2 * prod(roots)) == 0
        upper = q_cap * abundance(37**exponent) * abundance(271**2)
        for p in roots:
            assert factor(p) == {p: 1} and p not in (known_32 | known_128) and p % 64 != 1
            value = p
            while value < low or value % 12 != 1:
                value *= p
            upper *= abundance(value)
        assert upper < target
    assert (37**10 + 1) % 25 == 0 and 5 in PREFIX
    # A square at 271 forces a non-transfer recipient that cannot be simple.
    assert factor(271**2 + 1) == {2: 1, 36721: 1}
    assert 36721 not in (known_32 | known_128) and 36721 % 64 != 1
    assert abundance(271**2) * abundance(36721) > target

    def fresh(factors, allowed, modulus):
        return {p for p in factors if p != 2 and p not in allowed and p % modulus != 1}

    def check_band(known, cap, modulus, fixed_lower, fixed_upper, fixed_supply):
        cap *= abundance(37**11)
        remaining = target / (abundance(271**2) * fixed_lower)
        square_cap = cap * abundance(36721**2) * fixed_upper / fixed_lower
        assert remaining > square_cap
        lower = ceil(1 / (remaining - 1))
        upper = floor(1 / (remaining / square_cap - 1))
        assert lower == upper and lower in (43598, 44577) and lower % 12 != 1

        # At higher exponent for 271, enumerate the two small optional slots.
        upper_mass = cap * fixed_upper * abundance(271**4)
        assert target > upper_mass
        high = floor(2 * target / (target - upper_mass))
        first = ceil(1 / (target / fixed_lower - 1))
        for value in range(first + (1 - first) % 12, high + 1, 12):
            base = factor(value)
            if len(base) != 1 or base.keys() & known or gcd(value + 1, saturated) != 1:
                continue
            lower = target / (upper_mass * abundance(value))
            upper = target / (fixed_lower * abundance(value))
            assert upper >= lower > 1
            start = max(value + 1, ceil(1 / (upper - 1)))
            stop = floor(1 / (lower - 1))
            if start > stop:
                continue
            first_supply = Counter(factor(value + 1)) + fixed_supply
            force = fresh(first_supply, known | base.keys(), modulus)
            if len(force) > 1:
                continue
            if force:
                p = next(iter(force))
                power = p
                while power < start:
                    power *= p
                choices = []
                while power <= stop:
                    choices.append(power)
                    power *= p
            else:
                choices = range(start + (1 - start) % 12, stop + 1, 12)
            for second in choices:
                if second % 12 != 1 or gcd(second + 1, saturated) != 1:
                    continue
                other = factor(second)
                if len(other) != 1 or other.keys() & (known | base.keys()):
                    continue
                second_supply = factor(second + 1)
                combined = first_supply + Counter(second_supply)
                if any(combined[p] > 1 for p in PREFIX):
                    continue
                assert fresh(second_supply, known | base.keys() | other.keys(), modulus)

    check_band(known_128, cap_128, 256, Fraction(1), Fraction(1), Counter())
    check_band(known_32, cap_32, 64, abundance(square), abundance(square), Counter(factor(square + 1)))
    check_band(known_32, cap_32, 64, Fraction(1), abundance(small**4), Counter())
    print(f'{PREFIX}: the exponent at {TRANSFER} is at most 198 and is not divisible by 32.')


if __name__ == '__main__':
    verify()
