# What entropy equality does and does not force on a return cycle

Put \(H=A/2\). Everything below is conditional on the no-large-upward-edge
conclusion of section 2 of [EntropyGap](EntropyGap.md), and therefore on the
fixed-parameter rational abc input used there. It describes only the
hypothetical equality sequence inside that proof. Under the full hypotheses
of EntropyGap this sequence is already contradictory by its section 5. No
claim here applies to a general unitary-perfect payment cycle.

Before the final contradiction, the argument produces a peak \(q^e\), a
payment \(q^h\) of half the peak height, and a simple directed return from
\(q^e\) to the supplier of \(q^h\). Number the non-peak vertices from the
supplier upwards as \(X_1,\ldots ,X_d\). If \(y_j\) is the payment entering
\(X_j\), the exact row equations are

\[
 X_1+1=a_1q^h,\qquad
 X_j+1=a_jy_{j-1}\ (2\leq j\leq d),\qquad
 q^e+1=C_0y_d,
\]

with \(X_j=I_jy_j\). The conditional equality analysis gives

\[
 \log q^h=H+o(H),\quad \log q^e=2H+o(H),\quad
 \sum_{j=1}^d\log I_j=o(H),
\]

and section 5 gives

\[
 \log C_0=o(H),\qquad \max_j\log a_j=o(H).
\]

Thus this hypothetical entropy equality does force a positive directed
return cycle and makes the first incoming payment fill its target up to
\(o(H)\). The remaining hypothesis of
[CycleBalance61](CycleBalance61.md) is not automatic.

## The return has one full half-height of side output

Set \(T=\prod_{j=1}^d I_j\) and \(L=C_0\prod_{j=1}^d a_j\). The exact
return identity in EntropyGap is

\[
 L=Tq^{e-h}+D,\qquad 1\leq D\leq 2^{o(H)}.
\]

Consequently

\[
 \log L=H+o(H),\qquad
 \sum_{j=1}^d\log a_j=H+o(H).                 \tag{1}
\]

In particular \(d\to\infty\). Equality forces an unbounded number of
individually small outgoing multipliers whose product has height \(H+o(H)\).

## Exact compression and the large additive coefficient

The two marked vertices one would like to feed to CycleBalance61 are

\[
 X_1=I_1D_1,\quad D_1=y_1,\qquad X_2=q^e,\quad D_2=q^h.
\]

The first marked row is \(X_1+1=a_1D_2\). To compress the return from
\(q^e\) down to \(D_1\), start with

\[
 \alpha_d=1,\quad \beta_d=1,\quad \gamma_d=C_0,
 \qquad \alpha_dq^e+\beta_d=\gamma_dy_d.
\]

For \(r=d,d-1,\ldots ,2\), direct substitution gives

\[
 \alpha_{r-1}=I_r\alpha_r,\qquad
 \beta_{r-1}=I_r\beta_r+\gamma_r,\qquad
 \gamma_{r-1}=a_r\gamma_r.
\]

Hence

\[
 \alpha_1q^e+\beta_1=\gamma_1D_1,             \tag{2}
\]

where \(\alpha_r,\beta_r\) are positive odd and \(\gamma_r\) is positive
even. Moreover

\[
 \alpha_1=\prod_{j=2}^d I_j,\qquad
 \gamma_1=C_0\prod_{j=2}^d a_j,\qquad
 \beta_1\geq C_0\prod_{j=3}^d a_j.            \tag{3}
\]

Equations (1) and (3), with \(\log a_1,\log a_2=o(H)\), show

\[
 \log\alpha_1=o(H),\qquad \log\beta_1\geq H-o(H).       \tag{4}
\]

Thus (2) has the parity and positivity pattern of the closing row in
CycleBalance61, but its additive coefficient is not small. It has the same
logarithmic scale as the half-height vertex. This is the exact point where
the two-vertex balance theorem cannot be invoked.

The same obstruction survives any fixed number of positive substitutions.
Partition the return into a fixed number \(s\) of compressed blocks. After
deleting the \(O(s)\) boundary multipliers, whose total logarithm is
\(o(H)\), equation (1) leaves \(H-o(H)\) logarithmic multiplier mass inside
the blocks. Some block contains at least \(H/s-o(H)\). The recurrence above
shows that its positive additive coefficient contains the product of all
but at most one of those internal multipliers. Its logarithm is therefore at
least \(H/s-o(H)\), rather than \(o(H)\). Positive compression with all
displayed coefficients of logarithm \(o(H)\) requires the number of marked
blocks to tend to infinity. The fixed-\(k\) hypothesis in
[CycleResultant61](CycleResultant61.md) is not forced.

The varying-length estimate in [Pair62](Pair62.md) does not remove this
obstruction. Its coefficient budget contains
\(\sum_{i<k}\log(A_i+B_i+C_i)\). For the uncompressed return this includes
all but at most one of the terms \(\log(a_j+2)\). Since the omitted
multiplier has logarithm \(o(H)\), their sum is at least \(H-o(H)\) by
(1), whereas Pair62 assumes that the entire budget is \(o(H)\).

## A short congruence exists, but in the wrong parity cone

There is a useful near miss. From \(X_1+1=a_1q^h\) and
\(X_1=I_1D_1\),

\[
 a_1q^h\equiv1\pmod {D_1}.
\]

Also \(|e-2h|\log q=o(H)\). If \(e\geq2h\), then

\[
 D_1\mid a_1^2q^e-q^{e-2h},
\]

while if \(e<2h\), then

\[
 D_1\mid a_1^2q^{2h-e}q^e-1.
\]

Every displayed coefficient has logarithm \(o(H)\). However the leading
coefficient is even and the constant term is negative odd. The positive
odd-coefficient row required by the parity certificate is absent. Replacing
the negative term by a positive congruent residue can cost
\(\log D_1=H+o(H)\), and the entropy argument gives no bound preventing that.

## Exact remaining lemma

To turn this conditional equality return directly into the \(k=2\)
contradiction of CycleBalance61, it would suffice to prove:

> There are positive odd integers \(A,B\), with
> \(\log A+\log B=o(H)\), such that \(D_1\mid Aq^e+B\).

The natural positive composition supplies a suitable \(A\) but only a
coefficient \(B\) of height \(H-o(H)\). The exponent relation supplies
subexponential coefficients but with an even leading coefficient and a
negative constant. No assertion in the cut staircase, the vanishing
secondary-input estimate, or the balance identity controls the least
positive odd residue needed to pass between these two forms.

Therefore, conditional on section 2 of EntropyGap, equality forces the
return cycle and its balanced endpoint heights. It does not force a
fixed-length positive odd-coefficient compression. The missing input is a
small positive odd residue lemma, or a version of the parity certificate
that can use the signed even-leading-coefficient congruence above. Under the
full EntropyGap argument this is a structural diagnosis, not an additional
gap in that theorem, since section 5 already contradicts the hypothetical
equality sequence by a different suffix-flow argument.
