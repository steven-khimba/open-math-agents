"""Controls for the direct-even unsaturated parity lemma.

Run from the research root:
    python3 experiments/w9_direct_even_unsaturated_parity.py
"""


def multiplicative_order(base, modulus):
    value = 1
    for exponent in range(1, modulus):
        value = value * base % modulus
        if value == 1:
            return exponent
    raise AssertionError("order not found")


# A t=2 direct layer has order divisible by eight, so every recipient is
# 1 mod 8.  Here 41 is the only odd recipient of 3^4+1.
assert 3**4 + 1 == 2 * 41
assert multiplicative_order(3, 41) == 8
assert 41 % 8 == 1

# At a base 1 mod 8, the odd part of every successor is 1 mod 4,
# independently of its exponent.
for f in range(1, 10):
    assert (17**f + 1) // 2 % 4 == 1

# A product with exactly one 3 mod 4 factor cannot be 1 mod 4 while all
# other available fixed recipients are 1 mod 4.  This is the restricted
# k=2 obstruction.
assert (-1) ** 0 % 4 == 1
assert (-1) ** 1 % 4 == 3
assert (-1) ** 2 % 4 == 1

# Direct-recipient parity does not control a low simple descendant.  Nor
# does an even exponent determine the source-base residue.
assert 5**2 + 1 == 2 * 13 and 13 + 1 == 2 * 7
assert 3**2 + 1 == 2 * 5

print("direct even unsaturated parity controls passed")
