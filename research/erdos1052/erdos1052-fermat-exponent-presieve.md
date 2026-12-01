# Screening the finite Fermat exponent ranges

The [exponent horizons](erdos1052-fermat-exponent-horizons.md) put the four central exponents in finite ranges. The [order and abundance replay](erdos1052-fermat-exponent-presieve.py) screens those ranges without factoring the entire successor of any high power. It uses every odd prime below 32,768 and the separately certified baseline factors. The initial ranges already omit the complete phase exclusions listed in the [layer budget](erdos1052-fermat-exponent-layer-budget.md) and in the [singleton reduction](erdos1052-residual-641-square-five-seventeen-source.md).

| Pair | Base | Large odd factor | Exterior overflow | Too many rows | Abundance too small | Retained |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| (5, 17) | 641 | 0 | 56 | 860 | 94 | 13,679 |
| (5, 17), after singleton | 205441 | 0 | 0 | 6 | 1 | 839 |
| (13, 29) | 641 | 226 | 697 | 81 | 18 | 2,673 |
| (13, 29), after singleton | 205441 | 0 | 45 | 45 | 19 | 876 |

For each candidate exponent \(e=2^s m\), a prime of even order \(n\) for the central base occurs in the odd successor exactly when \(e\equiv n/2\pmod n\). The replay records these primes and determines their multiplicities by modular exponentiation. The copies supplied to each frozen exterior base must fit its remaining capacity. For each divisor \(d\mid m\), a primitive divisor has order \(2^{s+1}d\). If the known factors contain none of that order, reserve another internal row with base at least \(2^{s+1}d+1\). All exterior bases and initially seeded bases are in the order table, so a missing order cannot be assigned to any of those bases. The distinct orders give distinct recipients. In the \((5,17)\) even phases with \(s\ge2\), the required \(5\bmod8\) row is distinct from every central recipient and from the seeded bases.

Every known internal destination has an exponent floor from the incoming copies and the requirement that its dyadic cost be one. For each remaining free slot, use the smallest available abundance bound at a distinct optional base. An optional base above the table cannot improve these bounds, since its minimum square exceeds the last selected value. For this upper bound the optional bases may overlap the unspecified layer recipients. The resulting product can only overestimate the attainable abundance. If it is below the required target, the exponent is impossible. For example, 2,640 on 205441 in the post-singleton \((5,17)\) case is within the height and layer-count limits, but the row floors put the abundance below its target.

The 226 additional exclusions use the previously verified large-odd-factor replay, applied before the order screen. The counts combine previously known constraints with the order catalogue and abundance bounds. Further exact phase exclusions apply independently to its retained exponents.

## Independent check of the reservations

The four cases inherit their frozen rows, repeated-row floors,
and exponent ceilings from the linked reductions. Their remaining
widths are 17, 16, 14 and 13, respectively. In each case the
reduced target has exactly that 2-adic valuation in its numerator
and an odd denominator. The freeze leaves all remaining rows
repeated and of dyadic cost one. The order catalogue uses exact
orders for the sieve primes and for every frozen or initially
seeded base other than the central base. The baseline factors
divide a successor at a power-of-two exponent, which fixes their
orders. The central base cannot divide its own successor.
Consequently a missing primitive order requires a distinct row
outside the frozen, seeded and already recorded bases.

The odd part of the target is 3 modulo 4 for the two
(5, 17) cases and 1 modulo 4 for the two (13, 29) cases.
When 4 divides e in (5, 17), the central base and every
central recipient are 1 modulo 8, including recipients of
unseen orders. The only other seeded base is 3, whose cost-one
exponent is even. The required row congruent to 5 modulo 8 needs
its own slot. Its exponent is odd and at least three. Since
simple 5 is frozen, its base is at least 13.

For a free slot, the exponent scan enforces cost one and checks
only receiver moduli already saturated by known supplies. The
relevant residue cycles have period dividing 12, so the scan
covers every possibility. The chosen optional floors are below
(2048^2), the minimum row value of an optional base outside the
table. An actual free row is eligible in this broader list even
though the list also allows an unspecified missing-layer or parity
base. That overlap enlarges the abundance upper bound. A fresh
replay of the original screen reproduced rejection counts
1,010, 7, 796 and 109. The large-odd-factor filter was verified
separately and subsequently incorporated.
