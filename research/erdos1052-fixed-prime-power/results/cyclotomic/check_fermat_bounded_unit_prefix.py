"""Certify short nonunit prefixes cannot feed a long neutral unit tail."""

from math import gcd, isqrt

SPAN_LIMIT = 48
PRIME_LIMIT = 97


def moduli(limit):
    data = []
    for prime in range(3, limit + 1, 2):
        if any(prime % factor == 0 for factor in range(3, isqrt(prime) + 1, 2)):
            continue
        powers = [1]
        while 2 * powers[-1] % prime != 1:
            powers.append(2 * powers[-1] % prime)
        forbidden = {(1 - power) % prime for power in powers}
        data.append((prime, powers, forbidden))
    return sorted(data, key=lambda row: (len(row[1]) != row[0] - 1, row[0]))


def has_permitted_residues(prefix, data):
    residue, period = 0, 1
    terminal_span, terminal_deficit = prefix[-1]
    for prime, powers, forbidden in data:
        order = len(powers)
        common = gcd(period, order)
        eligible = []
        for exponent in range(residue % common, order, common):
            if gcd(exponent, order) != 1:
                continue
            terminal = powers[(exponent + terminal_span) % order] - terminal_deficit
            if terminal % prime in forbidden:
                continue
            if any((powers[(exponent + span) % order] - deficit) % prime == 0
                   for span, deficit in prefix[:-1]):
                continue
            eligible.append(exponent)
        if not eligible:
            return False
        if len(eligible) == 1:
            quotient = order // common
            if quotient > 1:
                difference = (eligible[0] - residue) // common
                correction = difference * pow(period // common, -1, quotient) % quotient
                residue += period * correction
                period *= quotient
    return True


def test_prefixes(span_limit, prime_limit):
    data = moduli(prime_limit)
    tested = surviving = 0

    def visit(prefix, last_gap):
        nonlocal tested, surviving
        span, deficit = prefix[-1]
        if last_gap > 1:
            tested += 1
            surviving += has_permitted_residues(prefix, data)
        for gap in range(1, span_limit - span + 1, 4):
            visit(prefix + ((span + gap, 2**gap * deficit + 1),), gap)

    visit(((0, 1),), 0)
    return tested, surviving


if __name__ == "__main__":
    tested, surviving = test_prefixes(SPAN_LIMIT, PRIME_LIMIT)
    assert (tested, surviving) == (2073942, 0)
    print(f"span at most {SPAN_LIMIT}, sieve primes through {PRIME_LIMIT}, "
          f"prefixes {tested}, survivors {surviving}")
