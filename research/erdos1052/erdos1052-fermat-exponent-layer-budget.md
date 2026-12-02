# Odd factors in the central exponent of the remaining simple-5 cases

The simple pair \((5,17)\) leaves a [17-row component centred at 641](erdos1052-residual-641-square-five-source.md) or a singleton \(641^2\) followed by a [16-row component centred at 205441](erdos1052-residual-641-square-five-seventeen-source.md). In either component, the exponent of the central base has at most three distinct odd prime factors.

Write that exponent as \(e=2^s m\), with \(m\) odd. For each divisor \(d\mid m\), the [Bang–Zsigmondy theorem](https://doi.org/10.1007/BF01692444) supplies a prime of order \(2^{s+1}d\) for the central base \(p\). Neither exceptional case applies to \(p=641\) or \(p=205441\), since neither \(p+1\) is a power of two and neither base is 2. Such a prime divides \(p^{2^s d}+1\), hence divides \(p^e+1\), and is \(1\bmod 2^{s+1}d\). The primes for different divisors \(d\) are distinct. If \(p^{2^s}+1\) already has \(c\) distinct odd prime factors, those factors can supply the \(d=1\) layer, and all \(d>1\) layers require other primes. Thus the successor needs at least \(c+\tau(m)-1\) distinct destinations.

In both components, the only exterior destinations are 5 and 17. The source at 641 can supply neither itself nor 5. It supplies 3 only at odd exponent, and 17 only at exponent \(8\bmod16\). When \(s\ge2\), every destination is \(1\bmod8\), and at least one internal row is \(5\bmod8\) by the [odd successor ratio](erdos1052-fermat-641-return-floors.md#combining-the-return-bound-with-the-residue-of-the-abundance). The latter row cannot serve as a destination in these phases. The resulting limits are

| \(s\) | Internal destinations at most | Exterior destinations at most | Baseline \(c\) at least | \(\tau(m)\) at most |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 16 | 0 | 2 | 15 |
| 1 | 15 | 0 | 1 | 15 |
| 2 | 14 | 0 | 2 | 13 |
| 3 | 14 | 1 | 3 | 13 |
| 4 | 14 | 0 | 4 | 11 |
| 5 | 14 | 0 | 2 | 13 |
| at least 6 | 14 | 0 | 1 | 14 |

For 205441, the source cannot supply 3 or 5. Its exponent cannot be \(2\bmod4\), since those successors overfill simple 17. The remaining phases therefore cannot supply 17 either. At odd exponent, the baseline factors 139 and 739 and the 14 internal destinations give \(\tau(m)\le13\). At \(s\ge2\), the parity row cannot be a destination, leaving at most 13, so \(\tau(m)\le13\) again.

Since \(\omega(m)\ge4\) would give \(\tau(m)\ge16\), every phase excludes that class. These are restrictions on the two central exponents. The [finite replay](erdos1052-fermat-exponent-layer-budget.py) checks the orders and baseline factors used in the tables.

## The remaining simple pair (13, 29)

The [source reduction for this pair](erdos1052-residual-641-square-gap.md) leaves 14 repeated rows after freezing the known small rows, or 13 after also removing a possible \(641^2\) singleton. The exterior destinations are \(3,7,11,13,29\), with only one available copy of 3. Neither central base can send to the compulsory base 5. Both have order 60 at the compulsory base 61, so at most one extra internal slot is available when \(s=1\).

For 641, the internal slot count is at most 12 at \(s=1\) and 11 otherwise. For \(s=0\), 3 is the only possible exterior destination. The other candidate 13 has order six, but a multiple of three on 641 would already overfill 3. For \(s=1\), 29 is the only possible exterior destination, and for \(s\ge2\) there are none. Using the same baseline counts as above gives \(\tau(m)\le11,13,10,9,8,10\) at \(s=0,1,2,3,4,5\), and \(\tau(m)\le11\) at \(s\ge6\).

For 205441, the internal count is at most ten, or eleven at \(s=1\). At \(s=0\) only 7 and 29 can be exterior destinations, and two baseline factors are known. At \(s=1\) only 13 can be exterior, and the square's odd successor has two distinct factors. At \(s\ge2\) none can be exterior. Thus \(\tau(m)\le11\) at \(s=0,1\), and \(\tau(m)\le10\) otherwise. This also excludes four distinct odd prime factors in either central exponent for \((13,29)\).

## Exact exclusions at fixed 2-adic valuation

If \(e\) is an odd multiple of \(d\), the verified factors of the odd successor of \(641^d\) divide that of \(641^e\). Reserve the 641 row, retain these mandatory supplies and vary its abundance between 1 and \(1+641^{-d}\). The [exact phase replay](erdos1052-fermat-exponent-phases.py) excludes every such exponent for \(d=16\) in both pairs, in 27,149 states for \((5,17)\) and 3,859 for \((13,29)\). It also excludes every odd multiple of 8 or 32 in \((13,29)\), in 246,050 and 314,527 states respectively. The exclusions apply to all odd multipliers in the stated cases.

In \((13,29)\), the [finite exponent horizon](erdos1052-fermat-exponent-horizons.md) is 4,151 on 641. Thus if \(4\mid e\) and an odd prime factor is at least 109, or an exact odd prime power factor is at least 163, the only possible 2-adic valuation is two. Valuations three through five are excluded above, and valuation at least six would require \(e\ge64\cdot109\). In valuation two the two mandatory baseline factors 81,569 and 1,034,849 can be retained explicitly, with a large odd-layer recipient reserved separately.

The [large-block bound](erdos1052-fermat-large-exponent-block.md#separate-recipient-for-an-even-baseline-layer) forces the reserved recipient to have base at least 873 and value above \(641^{39}\). Its exact order for 641 is \(8d\), with \(d\) odd, \(4d\le4151\), and with an odd factor of the prescribed size. There are 226 eligible orders. The replay checks a proposed prime by modular powers, ruling out quotients of its proposed order at each prime divisor. It retains both baseline factors and the visible parity condition. This search excludes the entire remaining large-odd-factor class in 40,016 states. In particular, whenever \(4\mid e\) in this branch, every odd prime factor is below 109 and every odd prime power dividing \(e\) is below 163.
