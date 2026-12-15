# Mersenne terminals pay cumulative prime-index cost

This note sharpens only the Mersenne-terminal branch of the unbounded
CoreBoundary analysis. It is independent of, and makes no edit to, the
frozen boundary-budget note.
The exact first-primes cap and its asymptotic form were already recorded in
`erdos1052-pratt-replenishment.md`; this note supplies explicit elementary
constants and applies that cap to the current boundary budget.

Let \(N\) be a unitary perfect number, put \(a=v_2(N)\), and let
\(\mathcal M\) be the set of simple terminal odd primes \(p\) whose successor
has no odd factor. Thus for every \(p\in\mathcal M\),

\[
 p+1=2^{c_p}
\]

for an integer \(c_p\ge2\). Write \(M=|\mathcal M|\), let
\(\ell_j\) be the \(j\)-th rational prime (\(\ell_1=2\)), and put

\[
 S_M=\sum_{j=1}^M\ell_j,\qquad S_0=0.
\]

Then the exact Mersenne cost bound is

\[
 \boxed{a+1\ge\sum_{p\in\mathcal M}c_p\ge S_M}.       \tag{1}
\]

Consequently, with the exact cap

\[
 \mu_{\mathbb P}(a)=
 \max\{m\ge0:S_m\le a+1\},
\]

one has

\[
 \boxed{M\le\mu_{\mathbb P}(a)}.                    \tag{2}
\]

## The Mersenne indices are distinct primes

If \(c_p=uv\) with \(u,v>1\), then

\[
 1<2^u-1<2^{uv}-1=p
\]

and \(2^u-1\) divides \(2^{uv}-1\). This contradicts primality of
\(p\). Hence every \(c_p\) is prime. Distinct terminals give distinct
indices, because \(2^c-1\) is strictly increasing in \(c\). If the indices
are arranged as \(c_1<\cdots<c_M\), it follows that
\(c_j\ge\ell_j\), which proves the second inequality in (1).

For the first inequality, the exact dyadic ledger says that the sum of
\(v_2(x+1)\) over all odd prime-power rows \(x\) is \(a+1\). A simple
terminal contributes the row \(x=p\) and therefore contributes exactly
\(c_p=v_2(p+1)\). Keeping only the rows in \(\mathcal M\) proves the first
inequality. No distribution theorem for Mersenne primes is being assumed.

## An elementary effective lower bound

The exact sum \(S_M\) is the strongest statement above. A convenient
asymptotic consequence follows from the elementary Chebyshev estimate

\[
 \vartheta(x)=\sum_{\substack{q\le x\\q\ {\rm prime}}}\log q
 \le 2x\log2.                                       \tag{3}
\]

The estimate (3), including its induction from the central binomial
coefficient, is proved in
[the residual primorial note](erdos1052-residual-primorial-bound.md#an-effective-family-with-all-small-bases-present).
For completeness, it gives an elementary prime-counting bound as follows.
For real \(x\ge e^2\), split the primes at \(\sqrt x\):

\[
 \begin{aligned}
 \pi(x)
 &\le \sqrt x+
     \frac{\vartheta(x)}{\log\sqrt x}\\
 &\le \sqrt x+\frac{4x\log2}{\log x}
 <\frac{4x}{\log x}.                               \tag{4}
 \end{aligned}
\]

Here \(\sqrt x\le x/\log x\) for \(x\ge e^2\), and
\(1+4\log2<4\). Applying (4) at \(x=\ell_j\) for \(j\ge5\), and checking
\(j=1,2,3,4\) directly, yields

\[
 \ell_j\ge\frac j4\log(j+1)\qquad(j\ge1).          \tag{5}
\]

Indeed, for \(j\ge5\), \(j=\pi(\ell_j)<4\ell_j/\log\ell_j\), while
\(\ell_j\ge j+1\). Summing (5), and retaining only the indices
\(\lceil M/2\rceil\le j\le M\), gives the explicit bound

\[
 \boxed{
 S_M\ge\frac{M^2}{16}\log\left(\frac M2+1\right)
 }\qquad(M\ge1).                                    \tag{6}
\]

Combining (1) and (6),

\[
 \boxed{
 a+1\ge\frac{M^2}{16}\log\left(\frac M2+1\right).
 }                                                   \tag{7}
\]

In particular,

\[
 M=O\!\left(\sqrt{\frac{a+1}{\log(a+2)}}\right).   \tag{8}
\]

To invert (7) without importing any stronger prime estimate, put
\(A=a+1\). If \(M\le A^{1/4}\), (8) is immediate for large \(A\). If
\(M>A^{1/4}\), then for \(A\ge256\),

\[
 \log(M/2+1)\ge\tfrac18\log A,
\]

so (7) gives \(M\le\sqrt{128A/\log A}\). Enlarging the absolute constant
covers the remaining finite range. Thus (8) uses only (3), not the prime
number theorem.

## Consequence for the unbounded-boundary branch

In the boundary notation \(K=|R|+M+C\), where \(R\) is the repeated odd
support and \(C\) counts the non-Mersenne terminals, the exact
repeated-column capacity gives \(C\le E_R=\sum_{r\in R}e_r\). Substituting
(2) improves the boundary budget to

\[
 \boxed{K\le |R|+E_R+\mu_{\mathbb P}(a)}.           \tag{9}
\]

If the Mersenne alternative \(M\ge K/3\) holds, let
\(q=\lceil K/3\rceil\). Then (1) and (6) give the completely explicit
estimate

\[
 \boxed{
 a+1\ge S_q
 \ge\frac{q^2}{16}\log\left(\frac q2+1\right)
 \ge\frac{K^2}{144}\log\left(\frac K6+1\right).
 }                                                   \tag{10}
\]

More generally, along any hypothetical family for which
\(|R|+E_R=o(K)\), one has \(C=o(K)\), hence \(M=(1-o(1))K\), and (7) forces

\[
 \boxed{a=\Omega(K^2\log K)}.                       \tag{11}
\]

These are necessary costs, not an exclusion of the Mersenne-heavy branch.
The argument neither assumes infinitely many Mersenne primes nor claims an
asymptotic formula for \(S_M\); the only prime-distribution input is the
elementary upper bound (3).
