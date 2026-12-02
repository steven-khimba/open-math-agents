# Exactly four residual rows at transfers through 524289

Under the [compressed-supplier decomposition](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite), Wall's known number \(146361946186458562560000\) is the only unitary perfect number with exactly four odd residual rows and binary transfer \(D\le524289\). The range includes every transfer of bit length at most nineteen. Since \(D\le2^a+1\), it covers all binary exponents \(a\le19\), including Wall's number at \(a=18\).

## Exact residual enumeration

The residual rows have distinct odd prime bases, total dyadic cost \(b=\operatorname{bitlength}(D)\), and abundance \(2^b/D\). Each \(p\mid D\) is a repeated residual base of exponent at least \(\max(2,v_p(D))\). The [replay](erdos1052-four-row-transfer-replay.py) visits 544,420 states through 4095, then 1,621,894, 812,929, 1,728,915, 3,345,112 and 6,164,146 for composite transfers in the extensions through 32769, 65537, 131073, 262145 and 524289 respectively. The last band includes 110,682 composite transfers and yields no additional residual tuples. The [prime-transfer exclusion](erdos1052-prime-transfer-exact.md) covers the primes in the extensions, including the 20,390 in the last band. The endpoint \(524289=3\cdot174763\) is composite. The resulting list satisfies the necessary residual conditions.

| \(D\) | Residual rows | Further check |
| ---: | --- | --- |
| 13 | \(9,17,25,169\) | [Small transfer exclusion](erdos1052-compressed-suppliers.md#exact-searches-on-the-binary-forest) |
| 15 | \(41,49,81,125\) | [Uncapped exclusion](erdos1052-transfer15-exclusion.md) |
| 27 | \(13,25,27,49\) | [All-phase exclusion](erdos1052-low-three-five-binary-phases.md#the-complete-exclusion-at-transfer-27) |
| 45 | \(7,9,13,25\) | [Small transfer exclusion](erdos1052-compressed-suppliers.md#exact-searches-on-the-binary-forest) |
| 125 | \(79,157,313,625\) | [Wall's number is the unique solution with this sole repeated core](erdos1052-terminal-prime-bounds.md#complete-classification-for-the-core-54) |
| 243 | \(23,137,547,2187\) | [Exact seed exclusion](erdos1052-transfer243-exact.md) |
| 343 | \(3,11,43,343\) | [Uncapped exclusion](erdos1052-transfer343-exclusion.md) |
| 441 | \(11,27,43,343\) | [Uncapped exclusion](erdos1052-transfer441-7203-exclusion.md) |
| 7203 | \(11,27,191,16807\) | [Uncapped exclusion](erdos1052-transfer441-7203-exclusion.md) |
| 65341 | \(361,8191,16381,32761\) | [Binary exclusion below](#transfer-65341) |

For coverage, enumerate rows in increasing order. For a remaining target \(R>1\) and \(k\) rows, the first value \(x\) satisfies

\[
 R\le(1+1/x)^k\le(1-k/x)^{-1}\quad (x>k),
 \qquad x\le\frac{kR}{R-1}.
\]

The bound on \(x\) also holds when \(x\le k\). After choosing the first two rows, write the remaining target as \(N/M\) in lowest terms, with \(\delta=N-M>0\). For the last two values \(x<y\),

\[
 (\delta x-M)(\delta y-M)=NM.
\]

Both factors are positive and the smaller is at most \(\sqrt{NM}\). Exact enumeration of the divisors of \(NM\) in that range gives all possible last pairs. Every prime dividing the denominator of a remaining target must be a base of one of the remaining rows. A denominator prime already used rules the prefix out. The calculation checks all remaining candidates for exact dyadic cost, distinct bases, and the mandatory powers from \(D\). The replay also closes the seed at \(a=18\) for \(D=125\) and verifies the product identity for Wall's number. In the extension the same ordered bound is also applied to the \(k-h\) optional rows after dividing the target by the maximum combined abundance of the \(h\) mandatory bases. The maximum uses the minimum allowed prime power at each mandatory base, so it only relaxes the target for the optional rows. If no optional row remains, the next row is generated directly as a power of one of the mandatory bases.

After choosing a row \(x\), the remaining target is multiplied by \(x/(x+1)\). Its new denominator can only have prime factors from the previous denominator and \(x+1\). Its numerator can only have prime factors from 2 and the row bases already chosen. The replay uses these supports for exact divisor enumeration and avoids refactoring large products.

## Transfer 65341

Here \(D=19^2\cdot181\), with two copies of 19 supplied by the binary group and one of the two copies of 181 supplied internally. Indeed,
\[
19^2+1=2\cdot181,\qquad
181^2+1=2\cdot16381,\qquad
16381+1=2\cdot8191,\qquad
8191+1=2^{13}.
\]

The [Pratt check](erdos1052-pratt-transfer65341.gp) excludes all \(a\le80\). By [Pratt cancellation](erdos1052-pratt-transfer.md), \(W_2(2^a+1)=a-15+W_2(D)=a+3\), the weights at 19 and 181 are respectively two and one, and those at the already occupied simple bases 8191 and 16381 vanish.

For all exponents the binary forest contains simple 3. If \(a\) is odd it comes directly from the seed. If \(a\) is even and 3 is absent, every simple seed prime would be \(1\bmod3\) since a prime \(2\bmod3\) would supply 3. The repeated seed factors are also \(1\bmod3\), contradicting \(2^a+1\equiv2\pmod3\).

Remove the simple row 3, whose successor is 4. The retained forest has abundance \((3D/2^{17})/(1+2^{-a})\). For odd \(a\) the deleted row has no parent, so the remaining spendable budget is \(D\), with a fixed factor 3 in the seed. For even \(a\) keep its incoming copy in the spendable budget \(3D\), relaxing the condition that its parent is a seed root. In both cases the [exact search](erdos1052-low-transfer-exact.md) starts at cost index 17 and product \(3D\), with no simple rows and with bases \(3,19,181,8191,16381\) omitted. The odd and even searches exhaust 13 and 918,332 states respectively, excluding the ledger at every exponent.

```sh
python3 erdos1052-four-row-transfer-replay.py
```
