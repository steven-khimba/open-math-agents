#!/usr/bin/env python3
from fractions import Fraction

Bq = Fraction(225503, 2**17)
assert Fraction(1) < Bq < Fraction(2)


checks = [
    (257, 1, 2),
    (257, 8, 10),
    (257, 38, 39),
    (65537, 1, 2),
    (65537, 8, 11),
    (65537, 9867, 9868),
]


def log_bounds(x: Fraction, terms: int = 200) -> tuple[Fraction, Fraction]:
    """Rigorous rational bounds from log(x)=2*sum z^(2k+1)/(2k+1)."""
    assert x >= 1
    if x == 1:
        return Fraction(0), Fraction(0)
    z = (x - 1) / (x + 1)
    z2 = z * z
    power = z
    partial = Fraction(0)
    for k in range(terms):
        partial += 2 * power / (2 * k + 1)
        power *= z2
    # For the positive omitted tail, replace every denominator by the first.
    remainder = 2 * power / ((2 * terms + 1) * (1 - z2))
    return partial, partial + remainder


log2_lo, log2_hi = log_bounds(Fraction(2))
logB_lo, logB_hi = log_bounds(Bq)


for s, u, forced in checks:
    logs_lo, logs_hi = log_bounds(Fraction(s, s - 1))
    denominator_lo = logs_lo + logB_lo / u
    denominator_hi = logs_hi + logB_hi / u
    # Exact rational interval proof of
    # forced-1 < log(2)/denominator < forced.
    assert log2_lo > (forced - 1) * denominator_hi
    assert log2_hi < forced * denominator_lo

# Exact h=1 exclusion at one exterior copy.
for s in (257, 65537):
    assert Fraction(2 * (s - 1), s) > Bq

# Exact singleton thresholds from 2*((s-1)/s)^h < B.
assert 2 * Fraction(256, 257) ** 38 >= Bq
assert 2 * Fraction(256, 257) ** 39 < Bq
assert 2 * Fraction(65536, 65537) ** 9867 >= Bq
assert 2 * Fraction(65536, 65537) ** 9868 < Bq

print("Fermat multi-vertex abundance-charge replay passed.")
