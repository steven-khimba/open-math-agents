# A bounded-mean ordinary path has a cost-flat long subrun

The ordinary-path estimate (12) in
[`erdos1052-near-saturated-binary-forest-new.md`](erdos1052-near-saturated-binary-forest-new.md)
produces paths whose length tends to infinity and whose **mean** dyadic
row cost is bounded.  This note records a stronger consequence: inside
each such path there is a still-growing contiguous subrun on which every
individual row cost is smaller than the subrun length by a logarithmic
factor.

The result is a combinatorial refinement of that existing estimate.  It
does not prove a uniform bound for the binary exponent.

## The cost-sequence lemma

Let

\[
 c_1,\ldots,c_h\in\mathbf Z_{\ge1},
 \qquad
 \sum_{i=1}^h c_i\le Ah,                             \tag{1}
\]

where \(A\ge1\).  For an integer \(T\ge1\), let \(R_T\) be the maximum
length of a contiguous interval on which every \(c_i\le T\), and put

\[
 \rho=\max_{T\ge1}\frac{R_T}{T},
 \qquad
 \sigma=\max\{1,\rho\}.                              \tag{2}
\]

The maximum in (2) exists: once \(T\ge\max_i c_i\), one has
\(R_T=h\), and \(h/T\) decreases with \(T\).

For every \(h\ge4\),

\[
 \boxed{
 \sigma\ge
 \min\left\{\frac{\sqrt h}{2},
              \frac{\log h}{8A}\right\}.
 }                                                     \tag{3}
\]

Here and below \(\log\) is the natural logarithm.  In particular, for
all sufficiently large \(h\), with the threshold depending only on
\(A\),

\[
 \boxed{\rho\ge\frac{\log h}{8A}.}                   \tag{4}
\]

Indeed, eventually \(\sqrt h/2\ge\log h/(8A)>1\), so (3) makes
\(\sigma>1\), and hence \(\rho=\sigma\).

### Proof

For \(T\ge1\), let

\[
 m_T=\#\{i:c_i>T\}.
\]

The other \(h-m_T\) positions form at most \(m_T+1\) contiguous
intervals, each of length at most \(R_T\le\sigma T\).  Therefore

\[
 h-m_T\le(m_T+1)\sigma T,
\]

and hence

\[
 m_T\ge\frac{h-\sigma T}{\sigma T+1}.                \tag{5}
\]

If \(\sigma\ge\sqrt h/2\), the first term in the minimum in (3)
already holds.  Suppose instead that

\[
 \sigma<\frac{\sqrt h}{2},
\]

and put

\[
 M=\left\lfloor\frac{h}{2\sigma}\right\rfloor.
\]

For \(1\le T\le M\), one has \(\sigma T\le h/2\).  Since
\(\sigma T\ge1\), equation (5) gives

\[
 m_T\ge\frac{h/2}{\sigma T+1}
      \ge\frac{h}{4\sigma T}.                        \tag{6}
\]

The strict inequality \(h/(2\sigma)>\sqrt h\) gives
\(M+1>\sqrt h\).  The elementary harmonic bound

\[
 H_M=\sum_{T=1}^M\frac1T\ge\log(M+1)
\]

therefore yields

\[
 H_M>\frac12\log h.                                  \tag{7}
\]

Finally, the layer-cake identity for positive integers gives

\[
 \sum_{i=1}^h c_i
 =h+\sum_{T\ge1}m_T
 \ge\sum_{T=1}^M m_T.
\]

Combining (1), (6), and (7),

\[
 Ah
 \ge\frac{h}{4\sigma}H_M
 >\frac{h\log h}{8\sigma}.
\]

Thus \(\sigma>\log h/(8A)\) in the second case.  Together with the
first case this proves (3), and the preceding observation proves (4).

## Application to an ordinary binary-forest path

Suppose \(P_j\) is a sequence of contiguous ordinary paths in actual
simple binary forests.  Write

\[
 h_j=|P_j|,
 \qquad
 c_x=v_2(x+1)\quad(x\in P_j),
\]

and suppose

\[
 h_j\longrightarrow\infty,
 \qquad
 \sum_{x\in P_j}c_x\le A h_j                         \tag{8}
\]

for one fixed \(A\).  These are precisely the conclusions supplied by
the bounded-average ordinary-path estimate (12) after passing to a
subsequence on which its right-hand side is bounded.

Choose a threshold \(T_j\) attaining \(\rho_j\), and choose a
corresponding contiguous subrun \(Q_j\subseteq P_j\) of length

\[
 \ell_j=R_{T_j}.
\]

For all sufficiently large \(j\), equation (4) gives

\[
 \ell_j\ge\frac{T_j\log h_j}{8A}.                    \tag{9}
\]

Since \(T_j\ge1\), this implies \(\ell_j\to\infty\).  Every row of
\(Q_j\) has cost at most \(T_j\), and (9) rearranges to

\[
 \boxed{
  \max_{x\in Q_j}v_2(x+1)
  \le T_j
  \le\frac{8A\ell_j}{\log h_j}
  =o(\ell_j).
 }                                                     \tag{10}
\]

Thus the long-path escape can be refined from bounded mean cost to a
long contiguous subrun whose largest individual cost is sublinear in
the subrun length.  The subrun remains unary and uncharged because it
is contained in an ordinary component.

For reference, the hypotheses leading to (8) in the binary forest are
those of (10)--(12) in the near-saturated note: if \(G\) is the number
of ordinary rows, \(P\) the number of maximal ordinary paths, and
\(G/P\to\infty\), then (12) supplies \(h_j\to\infty\); if additionally
\(C/G\) stays bounded, it supplies the fixed constant \(A\).  In the
linear-scale frontier this occurs after passing to the final subsequence
with \(V\ge\eta a\) and sublinear nonordinary population.

## Exact limitation

Equation (10) does not make the costs eventually constant, periodic, or
equal to one.  The modulo-15 residue example already recorded in the
near-saturated note remains an exact obstruction to such an inference:
from residue state \(1\), both cost \(1\) and cost \(5\) send the state
back to \(1\).  Arbitrarily long words in the alphabet \(\{1,5\}\)
therefore have bounded individual costs, and hence satisfy (10), while
their unit-cost runs may all have length one.

Those words are only residue-admissible; they do not assert simultaneous
primality of the affine rows or completion to a unitary perfect number.
The remaining task is correspondingly narrower but still arithmetic:
exclude actual-prime, unary, uncharged paths whose individual dyadic
costs are \(o(\ell)\), using global seed, transfer, or abundance
information beyond the mean-cost and endpoint-residue arguments.

