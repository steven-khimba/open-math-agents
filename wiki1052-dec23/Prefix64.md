# Adjacent prefix defects give one near-square, not two approximants

This tests whether the multiple-drop case left by
[HighPath63](HighPath63.md) can be excluded by rational spacing. The useful
calculation occurs in the adjacent prefix defects of
[Matching63](Matching63.md), built from the two parity-separated expansions
of [Fork63](Fork63.md). It gives a strong one-sided near-square identity.
It does not by itself give the two distinct rational approximations needed
for a spacing contradiction.

The calculation below is conditional on the physical cycle and matched
paths already constructed in Fork63 and Matching63. It does not show that an
arbitrary equality pattern has such a cycle.

## The adjacent-defect identity

Use the notation of Matching63. At the fixed dyadic scales
\(t_i=2^{-i-1}\),

\[
 I_i z_i=M_i r_i-B_i,
\]

where \(I_i,B_i\) are positive odd, \(M_i\) is positive even, and all three
have logarithm \(o(H)\). The prefix numerators and denominators satisfy

\[
 V_i=V_{i-1}M_i/z_i,\qquad
 W_i=W_{i-1}I_i/r_i,\qquad E_i=V_i-W_i>0.
\]

For every fixed \(i\), \(E_i\) is positive odd with \(\log E_i=o(H)\), and

\[
 \log r_i=\log W_i=t_iH+o(H).
\]

Set

\[
 R_i=B_iE_i+M_iI_iE_{i-1}.
\]

Equation (1) of Matching63 is precisely

\[
 M_iE_ir_i-B_iW_i=R_i.                              \tag{1}
\]

Thus \(r_i/W_i\) lies just above the small rational
\(B_i/(M_iE_i)\), at distance

\[
 \frac{R_i}{M_iE_iW_i}=2^{-t_iH+o(H)}.              \tag{2}
\]

Now use \(W_i=r_{i+1}W_{i+1}/I_{i+1}\) and equation (1) at
\(i+1\). Eliminating \(W_{i+1}\) gives the exact identity

\[
\begin{aligned}
 &B_iM_{i+1}E_{i+1}r_{i+1}^2
   -B_{i+1}I_{i+1}M_iE_i r_i\\
 &\hspace{35mm}=B_i r_{i+1}R_{i+1}
   -B_{i+1}I_{i+1}R_i.                              \tag{3}
\end{aligned}
\]

All factors other than \(r_i,r_{i+1},W_i,W_{i+1}\) in (3) have
logarithm \(o(H)\). Since \(r_{i+1}\) has positive limiting height,
the first term on the right eventually dominates the second. Put

\[
 A_i=B_{i+1}I_{i+1}M_iE_i,qquad
 C_i=B_iM_{i+1}E_{i+1}.
\]

Then

\[
 0<C_i r_{i+1}^2-A_i r_i<r_{i+1}2^{o(H)}.           \tag{4}
\]

In particular

\[
 0<\frac{C_i}{A_i}-\frac{r_i}{r_{i+1}^2}
   =2^{-t_{i+1}H+o(H)},                              \tag{5}
\]

where the last equality denotes logarithmic order. The two adjacent prefix
defects therefore force a subexponential rational approximation to the
ratio of one return payment and the square of the next.

## What rational spacing does prove

The approximant in (5) is unique among rationals of subexponential height.
Indeed two distinct reduced rationals \(a/b\) and \(c/d\), with all four
integers of logarithm \(o(H)\), differ by at least

\[
 1/(bd)=2^{-o(H)}.
\]

Both cannot lie within \(2^{-t_{i+1}H+o(H)}\) of the same real number.
More quantitatively, if two candidate approximants have denominator-log
rates \(sH\) and \(s'H\), the same argument forces equality whenever
\(s+s'<t_{i+1}\), after allowing the corresponding error terms.

Thus a second construction of a different small rational approximation to
\(r_i/r_{i+1}^2\) would exclude the configuration immediately. A certified
different reduced parity, for example, would suffice.

## Why the two prefix views coincide

There is only one approximant in the present algebra. Starting from the
output products \(V_i\) instead of the input products \(W_i\) does not give
a second rational. Substituting \(V_i=W_i+E_i\) and
\(I_iz_i=M_ir_i-B_i\) reduces the output calculation to (1), and adjacent
elimination again gives exactly

\[
 \frac{C_i}{A_i}
 =\frac{B_iM_{i+1}E_{i+1}}
        {B_{i+1}I_{i+1}M_iE_i}.
\]

The parity separation in Fork63 is what makes each \(E_i\) a nonzero odd
integer. It does not make the two adjacent approximants different. After
the path identities are imposed, the apparent input-side and output-side
fractions are the same rational before reduction.

Rational spacing alone also cannot contradict (4). Its elementary lower
bound for a nonzero integer difference is one, while (4) permits an error
of square-root size \(r_{i+1}2^{o(H)}\). Near-square Pell-type relations
show why an error on this scale is compatible with integer arithmetic in
the absence of an additional prime-power or parity restriction.

## Interaction with several upper-path drops

HighPath63 forces at least one macroscopic drop on the upper path. The
single-closing-drop regime is the one treated by Fork63 and excluded in
[Exclude63](Exclude63.md). With two or more macroscopic drops, rotating the
cycle can hide one large closing multiplier, but at least one other drop
remains in the coefficient budget, as quantified in
[Split63](Split63.md).

That remaining drop has positive logarithmic height. Consequently the
coefficients of a prefix approximation obtained after such a rotation need
not have logarithm \(o(H)\). The rational-spacing lower bound then loses
exactly the exponential margin used in the uniqueness argument above. Two
rotations supply two residual-cluster inequalities, not two controlled
small rationals approximating the same return ratio.

There is also a structural issue. A large drop can send its side mass into
a different descending branch. The cut and entropy equalities do not
identify that output with either of the two adjacent matched payments.
This is the aggregation freedom exhibited in
[Descent63](Descent63.md).

## Exact remaining target

The adjacent-defect route would close a multiple-drop half-return cycle if
one could obtain, for some fixed \(i\), a second fraction \(C'_i/A'_i\)
such that

\[
 \log A'_i+\log C'_i=o(H),qquad
 \left|\frac{C'_i}{A'_i}-\frac{r_i}{r_{i+1}^2}\right|
   =2^{-t_{i+1}H+o(H)},
\]

and prove \(C'_i/A'_i\ne C_i/A_i\). The current two defects, the
input-output symmetry, and a rotation of the same cycle do not provide this.
A genuinely independent return path, or a reduced two-adic condition that
survives all cancellations, would.

The rigorous gain is therefore (3)--(5), a one-sided adjacent near-square
constraint and uniqueness of its small rational coefficient. It is not an
exclusion of multiple drops. The exact obstruction is the absence of a
second distinct small approximant, together with the macroscopic coefficient
budget left by every additional drop.
