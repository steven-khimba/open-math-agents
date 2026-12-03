# Sparse terminal deficits extend the early-nonleaf test

Let an infinite ordinary supplier forest have rational limiting gain \(R=A/B\) and bounded total \(q\)-charge. Use a finite downward cut \(F\) containing all charged vertices, with dyadic valuation sum \(S\), charge \(W\), terminal prime product \(P_F\), and least future span \(h\). Write \(Bq^W=2^\nu D\) with \(D\) odd. The notation and fully frozen expansion are as in [the open-cut grid](open-cut-weighted-grid.md).

Choose an integer \(u\ge\max(h,S+\nu)\). Suppose all future vertices of span at most \(u\) are ordinary leaves. Let \(L\) be their number and \(d_*=\lfloor u/h\rfloor\). If a terminal prime of the cut is a Mersenne prime \(2^k-1\), then necessarily
\[
 \boxed{\quad k\le s_2(D)\binom{L+d_*}{d_*}
              +\epsilon u+O_{R,q,e}(1),\qquad
 \epsilon=4\log_2(h+1)/h,\quad}
\]
where \(s_2\) is the binary digit sum. In particular at \(u=O(h)\), this can force an early nonleaf even if \(u\ge2h\). No binary-period or bounded old-root assumption is needed. The count of fresh leaves can grow, provided its possible contribution to the digit sum remains small relative to \(k\).

## Proof of the Mersenne test

The gain tail has a series \(T(z)=\sum_{j\ge0}a_jz^j\) with nonnegative coefficients. A local future factor starts at its own span. Thus under the leaf-only assumption the coefficients through degree \(u\) are those of
\[
 \prod_{k'\text{ a fresh leaf span}\le u}(1-z^{k'})^{-1}.
\]
In particular they are nonnegative integers. Each such coefficient counts multisets of leaf spans with the prescribed sum. Every multiset counted through degree \(u\) has size at most \(d_*\), so \(\sum_{j\le u}a_j\le\binom{L+d_*}{d_*}\).

Put
\[
 H=D\sum_{j\le u}a_j2^{u-j},\qquad
 E=D2^u T(1/2)-H=A P_F2^{u-S-\nu}-H.
\]
This is a positive integer because the future expansion has positive terms of arbitrarily large degrees. The analytic tail bound gives \(E\le 2D\,2^{\epsilon u}\) for sufficiently large \(h\). Since \(2^k-1\mid P_F\), the integer \(E\) is the negative of \(H\) modulo \(2^k-1\).

Write \(H\) as a sum of \(t=s_2(D)\sum_{j\le u}a_j\) powers of two, counting repetitions. Reduce their exponents modulo \(k\). Then repeatedly replace two occurrences at slot \(i\) by one at slot \(i+1\bmod k\). This preserves the residue modulo \(2^k-1\) and strictly decreases the number of powers. If \(t<k\), the output is a nonempty proper subset of the \(k\) slots. It gives the positive reduced residue \(Y\) of \(H\) with at most \(t\) ones. Its complement \(2^k-1-Y\) has at least \(k-t\) ones, so
\[
 E\ge 2^k-1-Y\ge2^{k-t}-1.
\]
The analytic upper bound yields the claimed inequality. If \(t\ge k\) the inequality already holds.

## Bounded-depth unary terminals with unrestricted gaps

The same obstruction works for a terminal of the form \(r=2^k-\delta\), where \(\delta\) is a sum of a bounded number \(d_0\) of nonnegative powers of 2, each with exponent at most \(k-\ell\). Suppose along a sequence of cuts that \(\ell\to\infty\), \(u=O(\ell)\), \(u=O(h)\), and the number \(t=s_2(D)\sum_{j\le u}a_j\) is \(o(\ell)\). Then the leaf-only hypothesis is impossible for all sufficiently late cuts. The result applies in particular to a terminal reached from a Mersenne leaf of exponent \(\ell\) by a bounded number of neutral unary shifts. Their dyadic valuations may grow arbitrarily. If their total is \(g\), the terminal has \(k=\ell+g\), and the deficit consists of the term \(2^g\) from the starting leaf plus one power of 2 for each shift. Every such exponent is at most \(g\).

To prove the extension, use the same integer \(H\) and reduce each power \(2^j\) with \(j\ge k\) using \(2^k\equiv\delta\pmod r\). Replacing it by the positive powers in \(2^{j-k}\delta\) drops every exponent by at least \(\ell\). Because the starting exponents are at most \(u+\log_2D=O(\ell)\), after a bounded number of rounds we have a positive sum \(N\) with all exponents below \(k\) and \(t'=O_{d_0,u/\ell}(t)=o(\ell)\) terms. It represents the same residue. Split \(N=X2^k+Z\) with \(0\le Z<2^k\), so \(0\le X<t'\). Fold once to \(N_1=X\delta+Z\). If \(N_1\ge2^k\), fold once more, replacing it by \(\delta+N_1-2^k<(t'+1)\delta<2^k\). These folds keep a positive value. The final representative \(Y\) has
\[
 s_2(Y)\le t'+d_0\bigl(\log_2(t'+1)+2\bigr)=o(\ell).
\]
This follows by bounding \(s_2(Z)\le t'\), \(s_2(X\delta)\le d_0s_2(X)\), and noting that the last fold discards a high bit and adds \(\delta\). Since \(\delta\le d_0 2^{k-\ell}\), any value between \(r\) and \(2^k-1\) has at least \(\ell-O_{d_0}(1)\) ones. Therefore \(0<Y<r\). The least positive opposite residue is now
\[
 r-Y\ge2^{k-s_2(Y)}-\delta=2^{k-o(\ell)}.
\]
As \(r\mid P_F\), this lower bounds \(E\), contrary to its polynomial bound in \(h\). Indeed \(h\le u=O(\ell)\) and \(k\ge\ell\).

The nonnegativity in the deficit representation is essential for this reduction. A signed sparse deficit alone allows small opposite residues: the modulus \(2^{2a}-2^a+1\) divides \(2^{3a}+1\).

## Why comparable cuts require a genuine gap on old paths

For a given possible least future span \(h\), the cut of all vertices with span below \(h\) is downward closed and minimizes \(S\) among cuts with that least future span. Thus selecting a different downward cut cannot lower \(S/h\) below the canonical threshold value.

Suppose \(m\ge2\) pairwise disjoint infinite upward paths have consecutive spans \(a_i<h\le b_i\) across that canonical threshold. The vertices at the \(a_i\)'s are distinct terminals of the canonical cut, and their descendant subtrees are disjoint. Hence \(S\ge\sum_i a_i\). If \(S\le(2-\eta)h\), then at least \(m-1\) of the crossings satisfy \(h-a_i\ge\eta h/2\), and consequently have span jumps \(b_i-a_i\ge\eta h/2\). Otherwise the sum of all deficits \(\sum_i(h-a_i)\) is strictly less than \((m-2+\eta)h\). In particular two distinct infinite paths with relative span jumps tending to zero exclude all sufficiently late cuts with a fixed comparison margin \(\eta>0\).

The [rational-gain primitive endpoint models](infinite-sieve-ray-model.md) have bounded gaps on several disjoint upward paths and satisfy this last obstruction. Thus a general reduction to comparable cuts needs information beyond rationality, bounded gaps, isolated suffixes, and the sieve conditions in those models. The sparse-terminal test above is a different sufficient condition for forcing a nonleaf.
