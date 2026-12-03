"""Replay the exact quotient walk and small Mersenne obstruction."""

from math import gcd, prod


def prime_factors(value):
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            yield divisor
            value //= divisor
        divisor += 1
    if value > 1:
        yield value


def quotient(n, denominator):
    if denominator == 1:
        return 2**n + 1
    return (2**n + denominator - 1) // denominator


def check_denominator(denominator):
    power = 2 % denominator
    period = 1
    while power != 1:
        power = 2 * power % denominator
        period += 1
    length = (denominator - 1).bit_length()
    offset = 2 * denominator - 2**length
    j = 1
    while 2**j * offset < denominator:
        j += 1
    start = length + j
    assert 1 <= j < length
    small = quotient(start, denominator)
    assert small == 2**(j + 1) - 1
    factor = next(prime_factors(small))
    correction = denominator * small - 2**start
    affine_constant = (2**period - 1) * correction // denominator
    assert affine_constant * denominator == (2**period - 1) * correction
    assert quotient(start + period, denominator) == 2**period * small - affine_constant
    residue = -affine_constant % factor
    order = 1
    while residue:
        residue = (pow(2, period, factor) * residue - affine_constant) % factor
        order += 1
        assert order <= factor
    assert pow(2, start + order * period, denominator * factor) == (
        -correction % (denominator * factor)
    )
    assert start + factor * period + length + 1 <= 3 * denominator**2

    odd_states = [(n, quotient(n, denominator)) for n in range(start, start + 40)]
    odd_states = [(n, value) for n, value in odd_states if value % 2]
    for (lo, small), (hi, large) in zip(odd_states, odd_states[1:]):
        assert large + 1 == 2**(hi - lo) * small


def check_seed_path(exponent, prime, depth, denominator):
    assert depth < exponent
    assert prime == quotient(exponent - depth, denominator)
    if prime == 3 and denominator == 1:
        return 1
    power = (prime + 1) & -(prime + 1)
    bits = power.bit_length() - 1
    assert power <= 2 * denominator
    children = list(prime_factors((prime + 1) // power))
    if not children:
        assert 2**(exponent - depth) < 2 * denominator**2
        assert exponent < 4 * denominator**2 + 2 * denominator.bit_length() + 2
        return 1
    return sum(
        check_seed_path(exponent, child, depth + bits, denominator * prod(
            sibling for j, sibling in enumerate(children) if j != i
        ))
        for i, child in enumerate(children)
    )


def check_rational(numerator, denominator):
    start = 1
    while numerator * 2**start <= 2 * denominator:
        start += 1
    initial = start
    while True:
        scaled = numerator * 2**start
        small = scaled // denominator + 1
        if small % 2:
            break
        start += 1
    assert start - initial <= (denominator - 1).bit_length()
    assert 3 <= small <= max(4 * numerator, 8 * denominator) + 1
    correction = denominator * small - scaled
    period = 1
    while pow(2, period, denominator) != 1 % denominator:
        period += 1
    factor = next(prime_factors(small))
    modulus = denominator * factor
    assert any(
        numerator * pow(2, start + k * period, modulus) % modulus
        == -correction % modulus
        for k in range(1, factor + 1)
    )


def main():
    for denominator in range(3, 1000, 2):
        check_denominator(denominator)
    paths = sum(
        check_seed_path(exponent, root, 0, (2**exponent + 1) // root)
        for exponent in range(1, 25)
        for root in set(prime_factors(2**exponent + 1))
    )
    print(f"499 stationary denominators and {paths} exact seed paths checked")
    ratios = 0
    for denominator in range(1, 100, 2):
        for numerator in range(1, 17):
            if gcd(numerator, denominator) == 1:
                check_rational(numerator, denominator)
                ratios += 1
    print(f"{ratios} reduced rational quotient orbits checked")


if __name__ == "__main__":
    main()
