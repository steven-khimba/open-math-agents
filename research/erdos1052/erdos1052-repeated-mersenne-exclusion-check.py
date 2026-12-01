"""Integer boundary checks accompanying the written p-adic exclusion proof."""
z = 32
assert (z - 1) * 2 ** (2 * z - 1) > 3520 * z**4
# For every z >= 32, the consecutive ratio of
# (z-1)*2^(2z-1)/z^4 exceeds 4*(3/4)^4 = 81/64 > 1.
assert 4 * 3**4 > 4**4
print('Exact boundary and monotonic-factor checks passed.')
