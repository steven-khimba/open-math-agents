"""Verify the truncated square-root congruence by independent bit lifting."""

from math import comb
from random import Random


def catalan(index):
    return comb(2 * index, index) // (index + 1)


def square_root_near(m, h, length):
    target = m**2 - 2**(h + 2)
    root = m
    for bit in range(2, length + 1):
        if (root**2 - target) % 2**(bit + 2):
            root += 2**bit
        assert (root**2 - target) % 2**(bit + 2) == 0
    return root


def check(m, h, length, root):
    terms = (length + h) // (2 * h)
    assert terms >= 1 and abs(2 * terms * h - length) <= h
    bits = min(length, (terms + 1) * h)
    assert min(2 * bits - length, 2 * bits - 2 * terms * h) >= h
    truncated = m**(2 * terms) - 2 * sum(
        catalan(i - 1) * 2**(i * h) * m**(2 * terms - 2 * i)
        for i in range(1, terms + 1)
    )
    assert (m**(2 * terms - 1) * root - truncated) % 2**(bits + 1) == 0
    assert (truncated + 2 * catalan(terms - 1) * 2**(terms * h)) % m == 0


def main():
    random = Random(1052)
    for _ in range(500):
        exponent = 2**random.randrange(4, 10)
        h = 2 * random.randrange(1, (exponent + 5) // 6)
        assert 3 * h < exponent
        length = (exponent + h) // 2
        m = 2 * random.randrange(2**16) + 1
        check(m, h, length, square_root_near(m, h, length))

    exponent = 128
    seed = 2**exponent + 1
    small = 59649589127497217
    assert seed % small == 0
    for c in (small, seed // small):
        a = c.bit_length() - 1
        b = exponent - a
        u = c - 2**a
        v = 2**b - seed // c
        h = abs(a - b)
        length = max(a, b)
        if a >= b:
            m = u - 2**h * v
            root = m + 2**(h + 1) * v
        else:
            m = 2**h * u - v
            root = m - 2**(h + 1) * u
        check(m, h, length, root)
    print("500 lifted square roots and both exact F7 orientations checked")


if __name__ == "__main__":
    main()
