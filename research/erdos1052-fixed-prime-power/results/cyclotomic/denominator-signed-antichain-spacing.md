# Signed antichain spacing with a repeated binary seed divisor

Suppose an ordinary supplier packet has root product
\[
  P=\frac{2^a+1}{d},\qquad d>1\text{ odd}.
\]
Vertex multipliers are positive and even. Retain the notation
\(j_x,C_x,k_-,m_0\) and signed antichain masks from the
[binary spacing argument](binary-signed-antichain-spacing.md),
with \(m_0=\min(a,\min_x(j_x+C_x))\). Then, **without requiring
any unmarked root**, one has
\[
 (2^{m_0}-1)
 \prod_{\sigma_x=-1}(2^{j_x-1}-1)
 \prod_{\sigma_x=1}2^{j_x}
 \le 2^a+1 .
\]
Under its same precision condition
\(2^h\ge4(2k_-+1)\), \(h=\min_x j_x\), one obtains
\[
 \sum_x j_x-k_-+\min_x(j_x+C_x)\le a.
\]

Indeed the sign replacements give an odd nonzero proxy product
\(\widehat P\), with \(d\widehat P\equiv1\bmod 2^{m_0}\).
Since \(d>1\), this scaled proxy cannot equal 1, so
\(|d\widehat P|\ge2^{m_0}-1\). The relative product bound
\[
 |\widehat P|/P\le
  2^{k_-}\prod_x(x-1)^{-1}
\]
is unchanged. Multiplying its numerator and denominator by
\(d\) and using the lower bound above gives the result.
The logarithmic conclusion follows by the same rounding
of the negative factors.

More precisely let \(b_m\) be the least absolute value of
an integer \(b\equiv-2^{-m_0}\pmod d\), where the inverse is
taken modulo \(d\). Writing \(d\widehat P=1+2^{m_0}b\)
gives the stronger first factor \(2^{m_0}b_m-1\). This
factor uses only the fixed seed divisor and the reached
precision.

In the \(3^{11}\) odd prime-exponent branch with \(a>3\),
the binary seed has 3-part exactly 3, since
\(v_3(2^a+1)=1+v_3(a)=1\). Thus \(d=3\) here and the
all-marked case is legitimate. In general the lemma
covers any binary packet in which the binary seed directly
supplies at least one repeated-prime copy. It makes no
conclusion about which signed antichains must occur.
