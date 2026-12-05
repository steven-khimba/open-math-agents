# Residue budgets for aligned transfers near the dyadic ceiling

Let \(D>1\) be the actual binary transfer, \(b=\lceil\log_2D\rceil\) the residual dyadic cost, \(G=2^b-D>0\), and \(g=\log(D/G)\). The residual abundance is \(1+e^{-g}\). All unmarked logarithms are natural. For a repeated donor \(p^{e_p}\), let \(K_p\) be its exact group dyadic cost and \(V_{pq}\) its total valuation supplied to repeated \(q\), directly or via simple descendants. Then
\[
 A_p=\frac{2^{K_p}\prod_q q^{V_{pq}}}{p^{e_p}},
 \qquad 1<A_p<2,\qquad
 \sum_p\log A_p=\log(1+e^{-g}).
\]
Throughout the sums of different origin outputs count distinct physical payments.

## Exact per-origin residue lemma

One may cancel any chosen number \(H_p\) of self-return units with \(0\le H_p\le V_{pp}\); set \(f_p=e_p-H_p>0\) and \(V'_{pp}=V_{pp}-H_p\), leaving the other \(V'_{pq}=V_{pq}\). Fix any \(L_p\ge2\) dividing \(f_p\) and write
\[
 X_p=p^{f_p/L_p},\qquad
 R_p=\prod_q q^{\,V'_{pq}\bmod L_p},\qquad
 W_p=2^{K_p\bmod L_p}R_p .
\]
Here each remainder is the least nonnegative one. Factoring out the full \(L_p\)-th powers in the numerator gives an integer \(Y_p\ge1\) satisfying
\[
 A_p=W_p(Y_p/X_p)^{L_p}.
\]

The case \(Y_p=X_p\) is impossible, since \(W_p\) is an integer and \(1<A_p<2\). If \(Y_p>X_p\), then
\[
 \log A_p\ge L_p\log(1+1/X_p)\ge L_p/(2X_p).
\]
In particular this case needs \(X_p\ge (L_p/2)e^g\). If \(Y_p<X_p\), then
\[
 \log R_p+(K_p\bmod L_p)\log2
 > L_p\log\frac{X_p}{X_p-1}\ge L_p/X_p.
 \tag{1}
\]
This follows by taking logarithms and using \(Y_p\le X_p-1\). These inequalities do not require a fixed receiving support, a path decomposition, or a bound on branching.

For a set of donors \(P\), the sum of \(L_p/X_p\) over the exceptional case \(Y_p>X_p\) is at most \(2\log(1+e^{-g})\), since their abundances draw on a disjoint portion of the residual product. Consequently
\[
 \sum_{p\in P}\log R_p
 \ge \sum_{p\in P}\frac{L_p}{p^{f_p/L_p}}
      -\log2\sum_{p\in P}(K_p\bmod L_p)
      -2\log(1+e^{-g}).
 \tag{2}
\]
If all \(X_p<(L_p/2)e^g\), then every donor is in (1), and the last error can be removed while replacing \(L_p/X_p\) by the sharper \(L_p\log(X_p/(X_p-1))\).

The product \(R_p\) divides the actual omitted odd output whenever the selected payments, after removing the cancelled self-returns, have aggregate valuation divisible by \(L_p\) at each receiver. Indeed subtracting the selected valuations does not change any remainder; individual selected packets need not be multiples if their aggregate is. Thus (1) and (2) are genuine lower bounds on omitted odd transfer over disjoint origins, even when their simple paths overlap within each origin. With \(f_p/L_p\) and \(p\) bounded, each such donor costs a positive fixed multiple of \(L_p\) in dyadic cost or in nonaligned output. This also applies when only aligned self-returns have been cancelled and the other self-returns are charged among omitted transfers.

## Primitive receiving columns after full self-cancellation

Now cancel every self-return and put \(d_p=e_p-V_{pp}=f_p\). In a closed downstream set \(S\) of repeated donors, let \(g_q\) be the gcd of exterior valuation at \(q\) and all cross-donor valuations at \(q\) within \(S\), as in the [primitive determinant bound](erdos1052-primitive-transfer-forest.md). Then \(g_q\mid d_q\) and \(g_q\mid V_{pq}\) for \(p\ne q\). There are no outputs from \(S\) to another repeated group outside \(S\).

Fix a common \(L\ge2\) and any cohort \(P\subseteq S\) with \(L\mid d_p\) for each \(p\in P\). Since the fully cancelled numerators have no self-return, only columns with \(L\nmid g_q\) can contribute to their \(R_p\). Thus (2) implies the actual cross-traffic bound
\[
 \sum_{p\in P}\ \sum_{\substack{q\in S\setminus\{p\}\\L\nmid g_q}}
          V_{pq}\log q
 \ge \sum_{p\in P}\frac{L}{p^{d_p/L}}
       -\log2\sum_{p\in P}(K_p\bmod L)
       -2\log(1+e^{-g}).
 \tag{3}
\]
The left hand side is at most \(\sum_{q\in S:\,L\nmid g_q}d_q\log q\). If each \(p^{d_p/L}<(L/2)e^g\), the no-exception sharpening of (2) applies. In particular, if every recipient column has \(L\mid g_q\), the left side vanishes and the group costs must cover the entire lower bound. More generally, if \(p^{d_p/L}\le X_0\) for the cohort, then incompatible receiving columns must absorb at least \(|P|L/X_0-b\log2-2\log(1+e^{-g})\) log weight. This gives a necessary escape to misaligned columns even if they have arbitrarily many physical suppliers.

For each individual donor one may instead take any divisor of \(\gcd(d_p,\{g_q:V_{pq}>0,\ q\ne p\})\) as \(L_p\). All odd residues then vanish and (1) reads
\((K_p\bmod L_p)\log2>L_p\log(X_p/(X_p-1))\), unless \(X_p\ge (L_p/2)e^g\). This tests common outgoing primitive scales without requiring the same scale for different donors.

## Two logarithms when all odd residues vanish

If the fully cancelled odd numerator has every valuation
divisible by \(L\), the exact positive form is
\[
  \log A_p=(K_p\bmod L)\log2+L\log(Y_p/X_p).
\]
Here \(Y_p/X_p\) has rational logarithmic height at most
\(1+\log X_p\), since \(A_p<2\) and its remaining integer
multiplier is at least one, so \(Y_p\le2^{1/L}X_p\).
Both coefficients are at most \(L\). The two-logarithm
estimate of [Matveev](https://www.mathnet.ru/eng/im314)
then gives
\[
 g\ll (1+(d_p/L)\log p)\log(L+2).
\]
The sign of \(\log A_p\) ensures nonvanishing. If a
coefficient or a logarithm is zero, the remaining nonzero
term satisfies the same bound directly by rational spacing.
This estimate also constrains fully aligned cross-transfer
when \(X_p\) is growing.
