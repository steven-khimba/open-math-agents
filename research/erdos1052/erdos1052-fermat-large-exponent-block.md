# Large successor blocks forced by odd factors of an exponent

Let the central row be \(p^e\), with \(p\) odd, and let \(r\) be an odd prime dividing \(e\). Write \(H=r^{v_r(e)}\). The integer
\[
 D=\frac{p^e+1}{p^{e/r}+1}
\]
divides its odd successor. Write \(X=p^{e/r}\), so \(D=(X^r+1)/(X+1)\). If \(r\mid X+1\), lifting the exponent gives \(v_r(D)=1\). Otherwise \(X^r\equiv X\pmod r\) shows that \(r\nmid D\). Remove that possible single factor and put \(D'=D/\gcd(D,r)\).

If \(q\mid D'\), then \(p^e\equiv-1\pmod q\) and \(p^{e/r}\not\equiv-1\pmod q\). The latter follows since substituting \(X=-1\) into the quotient polynomial gives \(D\equiv r\pmod q\). Consequently the order of \(p\) modulo \(q\) is divisible by \(2^{v_2(e)+1}H\). In particular all these prime destinations satisfy \(q\ge2H+1\). The size of the block satisfies
\[
 D'>\frac{p^{e-e/r}}{2r},
\]
since \(p^{e/r}+1<2p^{e/r}\). If at most \(k\) internal rows qualify and no exterior prime does, their row values have product at least \(D'\). At least one therefore exceeds \((p^{e-e/r}/(2r))^{1/k}\).

## A single relaxation covers three classes on 641

For \(p=641\), the following three possibilities each force a block greater than \(641^{107}\) with all its prime destinations at least 219.

1. An odd prime \(r\ge109\) divides \(e\). Use \(e-e/r\ge r-1\) and \(641^{r-1}/(2r)\ge641^{108}/218>641^{107}\).
2. The exact odd part \(H=r^{v_r(e)}\) at some prime \(r\) is at least 163. Use \(r\le e\) and \(e-e/r\ge2e/3\). The cube of the resulting lower bound is \(641^{2e}/(8e^3)\), increasing for integers \(e\ge1\). At \(e=163\) it exceeds \((641^{107})^3\), since \(641^5>326^3\).
3. The exponent is divisible by 128. Its entire odd successor exceeds \(641^{128}/2\) and all its prime destinations are \(1\bmod256\).

The exponent is at least 109 in all three cases. With simple pair \((5,17)\), at most 15 internal rows qualify, since 3 is mandatory and 641 cannot supply itself. Hence one such row is above \(641^7\). With simple pair \((13,29)\), at most 11 internal rows qualify, since the mandatory rows at 5 and 61 are too small and 641 cannot supply itself. In this case one row exceeds \(641^9\). The frozen exterior bases in both pairs are below 219.

These inequalities let the same replay omit the 641 row and one unknown large recipient in each pair while forgetting both outgoing supplies. It uses the two abundance caps and the condition that the unknown recipient's prime is at least 219. The relaxation applies to all three classes even if a candidate satisfies several. It remains to exclude that relaxation in the two pairs.

The [layer budget replay](erdos1052-fermat-exponent-layer-budget.py) checks the finite inequalities for the three thresholds.

## Separate recipient for an even baseline layer

Suppose \(4\mid e\) and the large block comes from a large odd prime or odd prime power as above. Write \(s=v_2(e)\). The baseline successor \((641^{2^s}+1)/2\) divides the actual odd successor. All primes in this baseline layer have order exactly \(2^{s+1}\) for 641, so they differ from every prime in the retained odd layer. They are all \(1\bmod8\).

The baseline layer forces an internal recipient row of value at least \(1034849^2\). At \(s=2,3,4,5\), this follows from the verified factors of the baseline successors. At \(s=6\), the prime \(8200007297\) divides the baseline successor. At \(s\ge7\), dividing the baseline product by 17 if necessary and spreading it over at most 15 internal rows gives a row exceeding this floor. In the \((5,17)\) pair, a separate row \(5\bmod8\) is also required by the odd successor ratio. It can belong to neither layer.

For the retained odd layer, \(4\mid e\) raises its prime-base threshold to 873. It raises the product floor to \(641^{431}\), since \(e-e/r\ge4(r-1)\) when \(r\ge109\), or \(e\ge4\cdot163\) when \(H\ge163\). With at most 14 eligible internal rows in \((5,17)\) or 11 in \((13,29)\), this gives a recipient exceeding \(641^{30}\) or \(641^{39}\) respectively. The ordered replay can omit this recipient and the central row while reserving a visible row for the baseline layer. This refinement concerns the large odd-factor cases. When the exponent only has high dyadic valuation, the original anonymous bound uses the baseline layer itself.
