# Logarithmic lower bounds on the two origin forests

Use the exact separation in [dyadic-delivery.md](dyadic-delivery.md). For a unitary perfect number with nonempty repeated odd core \(c\), the two sets of full components are

\[
X_C=\{p^{e_p}:p\text{ is a repeated odd base}\}\cup S_C,\qquad
X_A=\{2^a\}\cup S_A .
\]

Set \(b=b_C\), the binary valuation spent by the core origin. If \(W\) is the repeated demand supplied by the dyadic origin, then

\[
\prod_{x\in X_C}(1+1/x)=\frac{2^b}{W},\qquad
\prod_{x\in X_A}(1+1/x)=\frac{W}{2^{b-1}},\qquad
2^{b-1}<W<2^b.
\]

Suppose the prime support of \(W\) is contained in a fixed finite set \(P\). The repeated bases of \(c\) need not lie in \(P\).

## Prefix estimate

For either side, order its \(k\) components as \(x_1,\ldots,x_k\) in increasing order and put \(r_i=\prod_{j\le i}(1+1/x_j)\). For \(i<k\), the logarithm \(\Delta_i\) of the remaining abundance is positive and at most \(k/x_{i+1}\). It is a linear form in \(\log 2\), the \(\log p\) with \(p\in P\), and \(\log r_i\). The coefficients of the fixed-prime logarithms are \(O_P(b+2)\), since \(\log W<b\log2\). The coefficient of \(\log r_i\) is \(-1\), and that term can be omitted for \(i=0\).

Apply the real rational case of [Matveev's lower bound for linear forms in logarithms](https://www.mathnet.ru/eng/im314). The logarithmic heights of the fixed primes are constants, and the remaining height is bounded by

\[
\log H(r_i)\le\sum_{j\le i}\log(x_j+1),
\]

where \(H(r)\) is the larger of the numerator and denominator of the reduced positive rational \(r\). Thus for a constant \(C_P\),

\[
\log(x_{i+1}+1)
\le \log(2k)+C_P\log(b+2)
       \left(1+\sum_{j\le i}\log(x_j+1)\right).
\]

With \(L_i=1+\sum_{j\le i}\log(x_j+1)\), this gives

\[
L_k\le\bigl(1+\log(2k)+C_P\log(b+2)\bigr)^k.
\]

The estimate uses the positivity of every remaining abundance factor. An exact zero linear form cannot occur at a proper prefix.

## Consequences

On the core side \(k_C=|X_C|\le b\), since every odd component spends at least one power of two. Also \(b\log2\le L_{k_C}-1\), since the binary valuation of a successor \(x+1\) is at most \(\log_2(x+1)\). Hence

\[
b\le (C'_P\log(b+2))^{k_C}
\]

after enlarging the constant. If \(k_C\) is bounded, this bounds \(b\), then \(W\), then \(c\) by [the exact delivery bound](dyadic-delivery.md). Quantitatively \(k_C\ge(1-o(1))\log b/\log\log b\) as \(b\to\infty\).

If the repeated support \(R\) is fixed and its maximum exponent \(E\) tends to infinity, then \(b<1+\log_2 W\le 1+E\sum_{p\in R}\log_2 p\). Since a component \(p^E\) occurs on the core side,

\[
E\log 3\le L_{k_C}-1\le(C'_R\log(E+2))^{k_C}.
\]

Thus \(|S_C|\ge(1-o(1))\log E/\log\log E\) for fixed \(R\). In particular a bounded number of core-origin simple primes cannot accommodate an escaping repeated exponent.

On the dyadic side the component \(2^a\) gives \(a\log2\le L_{k_A}-1\). Both \(b\) and \(k_A=1+|S_A|\) are at most \(a+2\), so

\[
a\le(C''_P\log(a+2))^{k_A}.
\]

Thus \(k_A\ge(1-o(1))\log a/\log\log a\) as \(a\to\infty\). If the support of \(W\) and the number of dyadic-origin simple primes are bounded by fixed data, then \(a\) is bounded. The explicit bounded-valuation result in [merged PR #41143](https://github.com/lefttosolve2/open-math-agents/pull/41143) then bounds \(n\).

These are mathematical restrictions on escape. They do not give an unconditional bound on the size of either forest and do not resolve H1.
