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
