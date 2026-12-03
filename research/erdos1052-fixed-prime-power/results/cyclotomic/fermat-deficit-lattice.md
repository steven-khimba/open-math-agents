# A lattice lower bound on Fermat factor deficits

Let \(E=2^t\) with \(t\ge1\) and let \(p>1\) divide \(2^E+1\). Suppose
\[
  p=Q2^B-\Delta,\qquad
  B\ge1,\quad Q,\Delta\text{ positive odd integers},\quad
  \gcd(p,Q)=1 .
\]
This includes a root component, or any union of such components,
of a pure Fermat packet. Put
\[
  a=\log_2\max(Q,\Delta),\qquad b=\log_2 Q,\qquad
  R=\log_2 p-1 .
\]
Then
\[
  (3a-b)R^2\le4Ea^2,\qquad
  \log_2\Delta\ \ge\ \frac{3R^2}{4E}-\frac32\log_2 Q.
  \tag{1}
\]
If \(\Delta\ge Q\), the last error term improves to
\(\tfrac12\log_2 Q\). In particular a neutral component
has
\[
 \log_2 \Delta\ge\frac{3(\log_2 p-1)^2}{4E}.
 \tag{2}
\]
This uses exact divisibility and does not require the binary
exponents of the root label to cluster.

## The elementary congruence and the hexagon

First \(Q\) and \(\Delta\) are coprime. The case \(Q=\Delta=1\)
cannot occur. In that case \(p=2^B-1>1\) and the order of 2
modulo \(p\) is exactly \(B\). Since \(2^E\equiv-1\pmod p\),
we would have \(B\mid2E\) and \(B\nmid E\). As \(E\) is a power
of two, this would give \(B=2E\), impossible because \(p\)
divides \(2^E+1\). Thus \(a>0\).

Consider the integer lattice
\[
 \Lambda=\{(m,y): m,\ell\in\mathbb Z,\ y=mB-\ell E\}.
\]
It has determinant \(E\). If \(m>0\), the evaluation
\(2^B\equiv\Delta/Q\) and \(2^E\equiv-1\pmod p\) give
\[
 \begin{array}{ll}
 p\mid \Delta^m-(-1)^\ell 2^yQ^m,&y\ge0,\\[2pt]
 p\mid 2^{-y}\Delta^m-(-1)^\ell Q^m,&y\le0 .
 \end{array}
\]
Neither integer is zero. When \(y\ne0\) the terms have
different parity. When \(y=0\), coprimality and the exclusion
of \(Q=\Delta=1\) give \(\Delta\ne Q\).

For real \(0\le m\le R/a\), take the vertical interval
\[
   am-R\ \le y\le R-bm .
\]
At every lattice point with \(m>0\) in this region, both
terms in the applicable congruence are at most \(2^R=p/2\).
They are integers and \(p\) is odd, so their signed
difference has absolute value strictly below \(p\), a
contradiction. Reflect this half-region through the origin.
The union is convex and centrally symmetric. Its area is
\[
 2\int_0^{R/a}\bigl(2R-(a+b)m\bigr)\,dm
    =\frac{(3a-b)R^2}{a^2}.
\]
No nonzero lattice point with \(m=0\) belongs to this
hexagon either, because then \(|y|\ge E>R\).
A centrally symmetric convex region of area greater than
\(4E\) contains a nonzero lattice point. Indeed its half-scale
copy would have area greater than a fundamental parallelogram
of \(\Lambda\); two of its points would differ by a nonzero
lattice element, and that difference lies in the full region.
This proves the first inequality in (1).

Since \(3a-b\ge2a\), that inequality first implies
\(a\ge R^2/(2E)\). Rearranging it and using this bound gives
\[
 a\ge \frac{3R^2}{4E}-\frac{bR^2}{4Ea}
   \ge \frac{3R^2}{4E}-\frac b2.
\]
Finally \(a\le\log_2\Delta+b\), with equality
\(a=\log_2\Delta\) if \(\Delta\ge Q\). This proves (1).

## A contribution from every root component

For a fixed core \(3^e\), let \(B_p\) be the total shift
2-valuation below and including a Fermat root \(p\), and
let \(k_p=\log_2(u_p+1)\) for its smallest ordinary leaf
\(u_p\). Cancellation gives \(p=3^{J_p}2^{B_p}-\Delta_p\).
The [path cover](limit-abundance.txt) gives
\(\Delta_p\ll_e 2^{B_p-k_p}\). For this estimate, charged
leaves number at most \(e\), and the neutral Mersenne
leaf exponents are distinct. Also
\(\log_2 p=B_p+O_e(1)\), since the component gain is below 2
and \(J_p\le e\). Applying (1) gives the shape-free bound
\[
 B_p-k_p\ge\frac{3(\log_2 p-1)^2}{4E}-O_e(1).
\]
For \(N\) Fermat roots, Cauchy–Schwarz and
\(\sum_p\log_2 p=\log_2(2^E+1)=E+o(1)\) give
\[
 \sum_p(B_p-k_p)\ \ge\ \frac{3E}{4N}-O_e(N).
\]
Compared with the earlier complementary-remainder estimate,
the leading coefficient rises from \(1/2\) to \(3/4\).
The bound counts internal span irrespective of the degree,
height, or leaf count of the individual components.

## Rounding in both directions

There is a stronger bound on components of sublinear bit length.
Under the same assumptions, suppose \(1\le B\le E\), put
\(k=\lfloor E/B\rfloor\) and \(x=E-kB\). Then
\[
 \log_2\Delta+b+4
   \ \ge\ 
   \max\!\left(\frac{B}{k+1},\,\frac{B-x}{k}\right)
   \ \ge\ \frac{B^2}{E+B}.
 \tag{3}
\]

If \(\Delta\ge Q2^{B-1}\), this holds directly. Otherwise
\(R\ge B+b-2\). The floor congruence
\(p\mid 2^x\Delta^k+Q^k\) gives
\(x+k\log_2\Delta>R\) whenever \(kb\le R\).
When \(kb>R\), use \(B/k<b+2/k\), making the right
side of (3) at most \(b+2\). Thus the floor congruence
always gives the bound \((B-x)/k\) with the stated error.

If \(x\ge kb+2\), the ceil congruence is
\[
 p\mid \Delta^{k+1}+Q^{k+1}2^{B-x},
 \qquad
 (k+1)b+B-x\le B+b-2\le R .
\]
This gives \((k+1)\log_2\Delta>R\).
If \(x<kb+2\) and \(kb\le R\), the floor congruence
instead gives \(k\log_2\Delta>R-x\ge B-kb-4\).
Those bounds both imply the first term of (3);
the case \(kb>R\) was already handled. This argument
keeps the larger power on the easier side of the
congruence, using the other rounding when the
coefficient \(Q\) makes that power too large.

For fixed \(k\), the ratio of the maximum in (3)
to \(B^2/E\) is at least
\((k^2+k+1)/(k+1)^2\). To see this, set \(z=E/B\)
in \([k,k+1)\). The ratio is the maximum of
\(z/(k+1)\) and \(z(k+1-z)/k\).
The first increases in \(z\), while the second
decreases for \(z\ge k\). They meet at
\(z=k+1/(k+1)\). Thus the leading coefficient
is at least \(3/4\) and tends to \(1\) if \(B=o(E)\).

For a pure packet with core \(3^e\), every rooted
component has \(B_p\le E\). For a proper root,
\(p\le (2^E+1)/3\) and \(B_p<\log_2 p+1\)
by the gain bound. For a sole root, the charge is
positive, because \(2^E+1\equiv2\bmod3\) for \(t\ge1\).
Then \(B_p<\log_2(p/3)+1\). Applying (3)
to the path-cover upper bound on the deficit gives
\[
 B_p-k_p\ge \frac{B_p^2}{E+B_p}-O_e(1).
\]
Since \(\sum_p B_p=E+O_e(1)\), Cauchy–Schwarz
now gives a second aggregate bound
\[
 \sum_p(B_p-k_p)\ge\frac{E}{N+1}-O_e(N).
\]
Both aggregate inequalities apply with no restriction
on branching.
