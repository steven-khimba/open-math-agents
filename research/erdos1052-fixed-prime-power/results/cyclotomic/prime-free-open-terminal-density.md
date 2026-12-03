# Prime-free windows in marked terminal forests

Consider the [passive terminal cut](passive-open-terminal-density.md) in a rational infinite supplier forest or a fixed-core finite binomial packet. From a numerical cut at label \(Y\), remove any group \(\mathcal P\) of complete disjoint terminal subtrees, and call the remaining cut \(F'\). Let \(S'\) be its dyadic span, \(h\to\infty\) the least span in \(\mathcal P\), and \(x=\log_2Y\), capped at the binary exponent in a finite packet. Require a window of fixed proportional length:
\[
 \min(2h,x)-\max(h,S')\ge\eta h
\]
for a fixed \(\eta>0\). There is no bound on the number, width, or terminal openness of the marked subtrees.

Put
\[
 L(h)=\log h\,\log\log h\,
       \frac{\log_4 h}{\log_3 h},
\]
using iterated natural logarithms. For each fixed \(0<\epsilon<1\), the marked forest has at least \(h^{1-\epsilon-o(1)}\) distinct early vertices with span below \(2h\) and internal dyadic cost \(\gg_\epsilon L(h)\) above their unique ordinary leaf. In particular it is impossible that every marked chain visible in this window has internal cost \(o(L(h))\), even if there are arbitrarily many such chains.

## Prime-free blocks and a forced span in each block

Let \(\Gamma\) be the fixed rational gain or the fixed rational normalization of the finite packet. Write \(H(z)\) for the positive marked gain series, as in [the open-terminal density lemma](passive-open-terminal-density.md). Its minimum nonconstant degree is \(h\), and its entire support below \(2h\) comes from individual marked vertex spans. Its coefficients through an integer \(u<2h\) have odd denominator dividing \(q^e\), since they are sums of the individual first-order coefficients \(q^{-J_v}\). With \(\epsilon_h=4\log_2(h+1)/h\), the analytic bound is \(H(2^{-\epsilon_h})\le2\). The exact comparison is
\[
 V=\Gamma/\rho(F')=H(1/2)+O\bigl((1+x)2^{-x}\bigr),
 \qquad V\ge H(1/2).
\]
The denominator of \(V\) divides \(2^{S'+O(1)}D_0\) for a fixed odd \(D_0\).

Consider an interior interval of length \(c_\eta h\) in the stipulated window, leaving another fixed proportional margin to both ends. At any integer \(u\) in this interval, the marked series truncated through degree \(u\) is strictly below \(V\), and the difference is at least \(c2^{-u}\) by rational spacing. If the next marked span is \(m>u\), the upper bound for this difference is \(2\cdot2^{-(1-\epsilon_h)m}+O((1+x)2^{-x})\); this also excludes no next span in the window if its first possible occurrence is too far ahead. The external term is negligible because \(x-u\gg_\eta h\). Thus every interval of length \(C\log h\) in this interior interval contains a marked vertex span, for a sufficiently large fixed \(C\).

We use the covering form of the prime-gap theorem. Residue classes of all primes up to \(z\) can cover a block of length \(\gg z\log z\,\log_3 z/\log_2 z\). The Chinese remainder theorem yields such composite blocks repeating at the primorial period, once their actual positions exceed \(z\). Take \(z=\epsilon\log h\). The period is \(h^{\epsilon+o(1)}\) and we may prescribe the block length \(g\gg_\epsilon L(h)\), much shorter than the period. There are \(h^{1-\epsilon-o(1)}\) complete blocks in the interior interval. [Ford, Green, Konyagin, Maynard and Tao, Definition 1, Lemma 1.1 and (1.2)](https://arxiv.org/abs/1412.5029)

Write one block as \([n+1,n+g]\), and set \(w=\lfloor g/2\rfloor\). A marked vertex with span in \([n+w+1,n+g]\) cannot lie within \(w\) dyadic bits above a neutral leaf: its unique leaf exponent would be prime and in \([n+1,n+g]\). Uniqueness of the leaf follows because two descendant leaves alone require span at least \(2h\). A charged leaf can contribute a smaller-overhead vertex only in the interval of length \(w\) starting at that leaf's span. Since the periodic blocks are separated by much more than \(w\), each of the at most \(e\) charged leaf paths affects at most one block. The eroded blocks are longer than \(C\log h\) for large \(h\), so each remaining block supplies a distinct early vertex with internal cost greater than \(w\), as claimed. This conclusion needs no clustering assumptions on the terminal leaf exponents themselves. This also gives a bound for distinct internal span cost. Discard any remaining block containing the span of a charged leaf, at a cost of at most \(e\) more blocks. In each remaining eroded block, take one forced vertex, then trace its unique leaf path. The path has dyadic edge intervals covering every integer from its leaf span through the forced span. Since that leaf is at most \(n\), its internal dyadic edge intervals contain the first \(w\) integers of the block. Those integers are disjoint between blocks, even when several blocks use the same path or edge. The sum of internal dyadic shifts among marked vertices of span below \(2h\) is therefore at least \(w\) times the number of blocks used.

One can let the sieve parameter decrease with scale. With \(z=\log h/\sqrt{\log\log h}\), the primorial period is
\[
 \exp\bigl((1+o(1))\log h/\sqrt{\log\log h}\bigr)=h^{o(1)},
\]
and the block length can be chosen
\[
 g\gg\log h\sqrt{\log\log h}\,\frac{\log_4 h}{\log_3 h}
      \gg\log h.
\]
This forces \(h^{1-o(1)}\) early vertices with internal cost at least a constant times this superlogarithmic scale, and at least \(h^{1-o(1)}\) total distinct early internal dyadic bits. This refinement applies to the endpoint result as well when \(\log_2D=o(g)\) at this choice of scale.

## Compressing the first-order gain of unit runs

For a neutral marked unit chain from a Mersenne leaf of exponent \(k\) to a terminal of span \(B\), the exact first-order contribution at \(z=1/2\) is
\[
 \sum_{j=k}^B2^{-j}=2^{1-k}-2^{-B}.
\]
Thus arbitrarily long runs yield just a shifted prime exponent and a terminal correction. More generally, partition any marked forest into its maximal runs of neutral unary unit edges. A run with first and last spans \(b_0,b_1\) and constant accumulated charge \(J\) contributes \(q^{-J}(2^{1-b_0}-2^{-b_1})\). Its start comes from a leaf or from a vertex where the neutral unit rule fails. Its end is a terminal or a child just below such a failure. The number of endpoint terms at any exponent \(j\) is \(O(j+e+1)\), again by covering every marked vertex by a leaf path.

### A marked two-sided endpoint density

In the two-sided [finite–limit disagreement cut](marked-disagreement-boundary.md), suppose \(q\ne3\) and ordinary 3 is isolated in the limit, with its finite supplier included. Strip high-leaf terminal subtrees on both sides, as in the [passive disagreement comparison](passive-open-terminal-density.md#removing-passive-mass-from-a-finitelimit-disagreement). Let \(U=2^bN/D\) be the retained low ratio with odd parts reduced. The marker gives \(v_3(U)=-1\). Suppose
\[
 \min(2h,x,a)-\max(h,-b)\ge\eta h,\qquad
 \log_2D=o(L(h)),
\]
where \(h\) is the smallest span in the two marked groups and \(x=\log_2Y\). The two marked forests then have at least \(h^{1-\epsilon-o(1)}\) distinct early endpoint positions occupied by marked terminals, breaks of the neutral unit rule, or children immediately below those breaks. In particular if all marked components are neutral pure unit chains, at least \(h^{1-\epsilon-o(1)}\) distinct terminal spans occur in the early window, even if the pure unit chains are arbitrarily long.

Indeed \(U\) differs from the ratio \(H_S(1/2)/H_T(1/2)\) of the marked series by \(O(2^{-a}+(1+x)2^{-x})\). The latter ratio is 1 plus the signed first-order terms, up to \(O(2^{-2h+O(\log h)})\). This estimate follows from the same analytic norm at \(z_0\): the non-first-order terms begin at \(2h\), the positive inverse product on one side has norm at most 2, and the product of the normalizing polynomials on the other has absolute norm bounded by \(\prod_v(1+z_0^{B_v})\). Collapse the first-order sum into signed run endpoints as just described.

A truncation of these endpoint terms through degree \(u\ge\max(h,-b)\) has denominator dividing \(q^e2^u\). Because \(q\ne3\), it cannot cancel the marked denominator of \(U\). Thus its absolute difference from \(U\) is at least \(2^{-u}/(Dq^e)\). In an interior proportional window, all the other errors are negligible relative to this spacing. If there are no endpoint terms until degree \(m>u\), the remaining endpoint sum is \(O((1+m)2^{-m})\) in absolute value. The next endpoint therefore lies within \(O(\log h+\log D)\) degrees in that window. Apply the same periodic prime-free blocks, shifted by one, to remove all beginnings of neutral leaf runs. The charged leaf beginnings are finitely many. Every remaining separated block forces one of the asserted terminal or break endpoints. The argument does not require the odd denominator to have bounded order or fixed prime support. The same proof applies to any marked odd prime other than \(q\) with negative valuation in \(U\).

### A one-sided obstruction to long open unit chains

There is a genuine contradiction in the one-cut setting if every marked component is a neutral pure unit chain and every marked terminal span is at least
\[
 2h+C_1\log h
\]
for a fixed sufficiently large \(C_1\). This version requires no marked prime in the rational denominator.

Write \(S_i=2^{1-k_i}-2^{-B_i}\) for the first-order gain of the chain with leaf exponent \(k_i\) and terminal span \(B_i\). Then \(H(1/2)=\prod_i(1-S_i)^{-1}\). The positive terms beyond first order include the square \(S_*^2\ge2^{-2h}\) from a least leaf. The total end corrections \(\sum_i2^{-B_i}\) are \(o(2^{-2h})\), because the multiplicity at any span is \(O(j+1)\) and all endpoints lie beyond \(2h+C_1\log h\). Consequently
\[
 H(1/2)>1+\sum_i2^{1-k_i}.
\]
Every truncation of the positive start sum is therefore strictly below \(V\), allows the same rational spacing \(c2^{-u}\), and differs from \(V\) by at most its unretained start tail plus \(O(2^{-2h+O(\log h)}+(1+x)2^{-x})\). The spacing forces \(O(\log h)\)-sized gaps between shifted prime starts throughout the interior proportional window, impossible by the periodic prime-free blocks. Thus a marked terminal span must be below \(2h+C_1\log h\).

For example, suppose all selected unit chains are still open and their actual next suppliers have multipliers at most \(\Lambda\) relative to their terminal primes, including any ordinary side factors. Each terminal is at least \(Y/\Lambda\), so its span is at least \(\log_2Y-\log_2\Lambda\). In the stipulated window the configuration is impossible when \(\log_2Y-\log_2\Lambda\ge2h+C_1\log h\): some selected chain must change its interior unit pattern, or some immediate later multiplier must exceed the proposed bound. This consequence has no restriction on the number of open roots or on the eventual component shapes.

For neutral marked forests, the [endpoint balance lemma](neutral-endpoint-balance.md) controls two endpoint-free windows even when the rational reference is dyadic and the run ends fall inside the window.
