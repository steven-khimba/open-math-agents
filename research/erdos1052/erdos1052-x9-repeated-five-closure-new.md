# Closing the threshold-nine complement classification

This note closes the Lean threshold-nine classification.  It proves that a
repeated physical row at base \(5\) cannot belong to the remaining complement
and that the repeated phase therefore leaves only the singleton \(\{3^2\}\).
It also proves that the simple phase leaves exactly \(\{3^2,5\}\), as asserted in
[`erdos1052-x9-stopped-complement-classification-new.md`](erdos1052-x9-stopped-complement-classification-new.md).

The proof uses only the exact remaining cut and the already established
threshold-nine constraints.  It does not assume that the remaining rows are a
forest, that their suppliers are unique, or that their exterior output is
trivial.

## Set-up

Let \(R\) be the remaining physical odd-row set at \(X=9\), and write


\[
 A_R=\prod_{p\in R}\frac{p^{e_p}+1}{p^{e_p}},\qquad
 C_R=\sum_{p\in R}v_2(p^{e_p}+1).
\]

Let \(I_R\) and \(O_R\) be the exact exterior input and output products.
The formal stopped-closure development proves

\[
 I_RA_R=2^{C_R}O_R,                                 \tag{1}
\]

as well as \(1<A_R<2\) for nonempty \(R\).  The lower inequality is simply
the strict product inequality \(p^{e_p}+1>p^{e_p}\); it does not use global
abundance.

Assume for contradiction that \(3^2\in R\) and that a repeated row
\(5^{e_5}\in R\), where \(e_5\ge2\).  The existing exact Lean lemmas give

\[
 |R|\in\{3,4\},\qquad C_R\in\{3,4\},\qquad
 I_R\in\{3,9\}.                                     \tag{2}
\]

Put \(K=2^{C_R}O_R\).  Since \(O_R\) is a positive integer, \(K\) is a
positive multiple of \(2^{C_R}\).  Equations (1) and \(1<A_R<2\) give

\[
 I_R<K<2I_R.                                         \tag{3}
\]

If \(I_R=3\), then (3) says \(3<K<6\), whereas \(C_R\ge3\) and
\(O_R\ge1\) give \(K\ge8\).  Hence \(I_R=9\).  Now

\[
 9<K<18.
\]

If \(C_R=3\), \(K\) is a positive multiple of \(8\); if \(C_R=4\), it is a
positive multiple of \(16\).  In either case the interval contains exactly
one permitted value:

\[
 \boxed{K=16},\qquad \boxed{A_R=\frac{16}{9}}.       \tag{4}
\]

This argument deliberately does not determine \(O_R\).  The two formal
possibilities are \((C_R,O_R)=(3,2)\) and \((4,1)\); the abundance contradiction
below eliminates both at once.

## The four-row abundance ceiling

Remove the two compulsory rows \(3^2\) and \(5^{e_5}\) from \(R\).  By (2),
there are at most two rows left.  Each remaining base is an odd prime distinct
from \(3\) and \(5\), hence is at least \(7\).  For every such row,

\[
 \frac{p^{e_p}+1}{p^{e_p}}
 =1+\frac1{p^{e_p}}
 \le \frac87.                                       \tag{5}
\]

The repeated-\(5\) hypothesis gives \(5^{e_5}\ge25\), and therefore

\[
 \frac{5^{e_5}+1}{5^{e_5}}\le\frac{26}{25}.         \tag{6}
\]

Using \(A(3^2)=10/9\), (5)--(6), and padding a missing extra row by a factor
of \(1\le8/7\),

\[
 A_R
 \le \frac{10}{9}\frac{26}{25}\left(\frac87\right)^2
 =\frac{3328}{2205}
 <\frac{16}{9}.                                     \tag{7}
\]

Indeed, after cross multiplication the final strict inequality is

\[
 3328\cdot9=29952<35280=2205\cdot16.
\]

This contradicts (4).  Thus a repeated row at base \(5\) cannot lie in
\(R\).

## Consequence for the stopped complement

The threshold-nine phase dichotomy now has no surviving repeated-\(5\)
remaining branch.  If the row at \(5\) is repeated, it must belong to the
stopped closure.  The exact cut then forces

\[
 R=\{3^2\},\qquad I_R=9,\qquad C_R=1,\qquad O_R=5.
\]

In the simple-\(5\) phase, any nontrivial exterior output would contain a
repeated physical prime at least \(7\): exterior simple columns cannot be hit,
while \(3\) and \(5\) already lie in \(R\).  Since the compulsory pair spends
at least two dyadic units, the cut bound \(2^{C_R}O_R<2I_R\le18\) excludes such
an output.  Thus \(O_R=1\).  The input alternatives then give either
\((I_R,C_R)=(3,2)\) or \((9,4)\).  The latter would require abundance \(16/9\),
but the two compulsory rows and at most two extras have abundance at most

\[
 \frac{10}{9}\frac65\left(\frac87\right)^2
 =\frac{256}{147}<\frac{16}{9}.
\]

Hence the simple phase has \(C_R=2\), and the row-count bound forces
\(R=\{3^2,5\}\).  Its exact cut data are

\[
 I_R=3,\qquad C_R=2,\qquad O_R=1.
\]

The companion Lean file
[`erdos1052-x9-repeated-five-closure.lean`](erdos1052-x9-repeated-five-closure.lean)
formalises the strict lower abundance, the exact multiplier step (4), and the
finite-product ceiling (7) over the at-most-two-element set

\[
 (R\setminus\{3\})\setminus\{5\}.
\]

The companion packages the repeated contradiction as
`x9_repeated_five_not_remaining`, proves the repeated singleton and simple
pair equalities, and ends with `x9_remaining_complement_classification`.
That theorem kernel-checks the exact trichotomy:

1. \(R=\varnothing\);
2. \(R=\{3^2,5\}\) with simple \(5\) and cut data \((I_R,C_R,O_R)=(3,2,1)\);
3. \(R=\{3^2\}\) with repeated \(5\) in the stopped closure and cut data
   \((I_R,C_R,O_R)=(9,1,5)\).

The pinned checker reports only `propext`, `Classical.choice`, and
`Quot.sound` for all ten companion theorems and rejects `sorryAx`.
