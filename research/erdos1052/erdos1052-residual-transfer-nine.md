# Residual abundance exclusions beginning at transfer nine

Transfer 9 is impossible by a short residual bound. The same
cost calculation excludes transfer \(3^7=2187\) and 147 other
odd transfers in \([115,10000]\), independently of the shape
or size of the binary forest. The
[exact replay](erdos1052-residual-transfer-nine.py) lists the
excluded transfers with `--list`.

## The residual budget

For odd binary transfer \(T>1\), put \(b=1+\lfloor\log_2T\rfloor\).
The [binary-group balance](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite)
requires the odd components outside the binary forest to have
product of abundances \(2^b/T\) and combined dyadic cost \(b\).
The factor of a residual prime power \(q^e\) is
\(1+q^{-e}\), its cost is \(v_2(q^e+1)\), and the bases of
the components are distinct. Every \(q\mid T\) is a mandatory
repeated base with \(e\ge\max(2,v_q(T))\).

For \(T=9\), there are at most four residual components and
one of them is a power of 3 at least 9. The three largest
remaining abundance factors are bounded by those of 5, 7 and
11. Hence the residual abundance is at most
\[
 \frac{10}{9}\frac65\frac87\frac{12}{11}
 =\frac{128}{77}<\frac{16}{9}.
\]
This gives a direct independent proof of a case already covered
by the [exhaustive small-transfer certificate](erdos1052-compressed-suppliers.md#exact-searches-on-the-binary-forest).

## Maximizing abundance under the dyadic cost bound

We retain distinct prime bases and the dyadic budget. The
other balance constraints can only lower this upper bound.
For a prime \(q\equiv1\pmod4\), every exponent costs one
unit, so take the smallest available exponent. For a prime
\(q\equiv3\pmod4\), the cost is one at even exponent and
\(v_2(q+1)\) at odd exponent. The smallest allowed exponent
of each parity maximizes the abundance at its cost. For an
optional prime, these choices are \(q\) and \(q^2\).

Let \(r\) count the mandatory repeated bases. At most \(b-r\)
optional components can occur. Scan prime bases through the
\((b-r)\)-th available prime congruent to \(1\pmod4\). Any
optional base larger than this cutoff can be replaced by an
unused prime congruent to \(1\pmod4\) below the cutoff. The
replacement costs one unit and gives at least as much abundance.
Repeating this replacement keeps the bases distinct and proves
that the finite table suffices for the upper bound.

The replay keeps the largest rational abundance at each
possible cost. It reserves one unit for each mandatory base,
processes the optional bases first, and then processes the
mandatory factors with any additional cost. The final maximum
allows all costs at most \(b\). At \(T=2187\), for example, the
maximum of this relaxation is attained by
\(6561,5,7,11,13,17,19,29\), whose costs sum to 12. It is
\[
 \frac{3952640}{2127411}<\frac{4096}{2187}.
\]
Therefore transfer \(3^7\) cannot occur for any binary exponent.
Among odd transfers from 115 through 2,000, the same test
excludes 43. Extending the scan through 10,000 gives 148 in
total. These counts describe the reach of this residual test,
including transfers that may also have separate obstructions.
