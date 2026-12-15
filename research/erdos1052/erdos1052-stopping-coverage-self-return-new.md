# Stopping coverage bounds the unaccounted self-return

The successor-stopping lemma can retain the factors that a finite
certificate does not follow.  Record displayed self-return separately from
unselected odd factors.  Combining that bookkeeping with the established
compressed-group size estimate gives

\[
 (e-H-h)\log s
 <K\log2+\log(VU/O_0)+\log(3H/e).                 \tag{1}
\]

Here `s^e` is a repeated odd origin, `H=e-V_{s,s}` is its exterior input
valuation, `h` is the potential self-return displayed in the certificate,
`K` is the source-plus-certificate dyadic cost, and `V,U` are the omitted
direct and internal odd products.  Thus self-return not exposed by the
certificate requires dyadic cost or exponentially large omitted successor
mass.  The phrase *unaccounted self-return* has its literal meaning when the
vertices carrying the displayed `h` are known to be physical simple rows.  In
an alternative certificate they may instead stop as repeated rows; then `h`
is a formal weakening parameter, not a claim that those copies occur.

This is unconditional for any actual unitary perfect number and any valid
finite stopping certificate.  It assumes neither a Fermat source, the
threshold-nine saturated block, nor disjointness from a special reciprocal
component.  It is an algebraic synthesis of the existing stopping-output and
compressed-group size lemmas, not an independent closure theorem.  In
particular it implies a bound only after a genuinely new hypothesis or
argument controls `2^K VU`.

## Augmented stopping data

Let `G` be the complete compressed group of `s^e`, and let `O_G` be the odd
product, with valuation multiplicity, which `G` supplies to repeated bases
different from `s`.

Start with a finite stopping-certificate forest as in
[`erdos1052-successor-stopping-output-charge-new.md`](erdos1052-successor-stopping-output-charge-new.md).
At an internal vertex labelled by `p`, choose `h_p>=0` displayed copies of
the self-return to `s`, in addition to the selected child occurrences, and
write the exact factorisation

\[
 p+1=2^{c_p}s^{h_p}u_p
       \prod_{q\text{ selected child}}q^{m_{pq}}.    \tag{2}
\]

The odd integer `u_p` is the complete unselected quotient.  Undisplayed
copies of `s` therefore remain in `u_p`.  Every leaf is forced repeated by
the original stopping condition, or by another independently established
repeated-row condition.  Internal labels and selected transfer occurrences
obey the original disjointness rules.  An internal direct root has
multiplicity one; a root selected more than once is already repeated and is
used as a leaf.

Put

\[
 C=\sum_{p\text{ internal}}c_p,
 \qquad h=\sum_{p\text{ internal}}h_p,
 \qquad U=\prod_{p\text{ internal}}u_p.              \tag{3}
\]

Shared prefixes are counted once.  Let `Z` be the product of the selected
direct root occurrences.  With `c_0=v_2(s^e+1)`, define `V` by

\[
 s^e+1=2^{c_0}VZ.                                    \tag{4}
\]

Finally, `O_0` may be any already certified output of `G` whose transfer
occurrences are disjoint from the selected certificate occurrences.  Its
occurrences may occur in the omitted products `V,U`; this causes no double
counting, because omitted occurrences do not contribute to the stopping
charge.  It merely makes the eventual lower bound more conservative, and an
explicit common factor can be cancelled from `O_0` and `VU`.

## Coverage lemma

For a certificate subtree rooted at `p`, let `C_p,h_p^*,U_p` be its aggregate
data and let `L(p)` be the original recursive stopping charge.  Then

\[
 \boxed{L(p)\ge {p\over2^{C_p}s^{h_p^*}U_p}.}        \tag{5}
\]

For a leaf this is equality.  At an internal vertex, induction over its
selected children and (2) gives

\[
 \prod_q L(q)^{m_{pq}}
 \ge {\prod_q q^{m_{pq}}
       \over2^{C_p-c_p}s^{h_p^*-h_p}U_p/u_p}
 ={p+1\over2^{C_p}s^{h_p^*}U_p}
 >{p\over2^{C_p}s^{h_p^*}U_p}.
\]

The other argument of the minimum defining `L(p)` is `p`, which is also at
least the right side of (5).  Multiplication over the direct roots gives

\[
 L(\mathcal F)\ge {Z\over2^Cs^hU}.                   \tag{6}
\]

If an internal label is actually repeated, the branch stops earlier and its
label contributes to `O_G`; this is the first argument of the minimum.  If it
is simple, (2) is its exact successor factorisation.  Thus no displayed row
is assumed simple without retaining the repeated alternative.

The stopping-output lemma, occurrence-disjointness of `O_0`, and (4)--(6)
give

\[
 \boxed{
 O_G\ge {O_0(s^e+1)\over2^{c_0+C}s^hVU}.
 }                                                    \tag{7}
\]

## Unaccounted-return inequality

The established size estimate for a repeated-origin group is

\[
 e<3H{s^H\over O_G}.                                  \tag{8}
\]

Substitution of the lower bound (7) has the important direction

\[
 e
 <{3H\,2^K s^{H+h}VU\over O_0(s^e+1)},
 \qquad K=c_0+C.
\]

Equivalently,

\[
 \boxed{
 eO_0(s^e+1)<3H\,2^K s^{H+h}VU.
 }                                                    \tag{9}
\]

Since `s^e+1>s^e`, this proves (1).  If
`r=e-H-h>0`, two useful forms are

\[
 \boxed{
 VU>{eO_0\over3H\,2^K}s^r
     \ge {O_0\over3\,2^K}s^r,
 }                                                    \tag{10}
\]

and

\[
 \boxed{
 r<{K\log2+\log(VU)+\log3\over\log s}.
 }                                                    \tag{11}
\]

The nontrivial control hypothesis is now explicit.  For example, only if a
separate argument proves

\[
 2^K VU\le s^B                                         \tag{12}
\]

does the certificate imply

\[
 e-H-h<B+\log_s3.                                     \tag{13}
\]

Without (12), or another estimate of comparable content, (9) is compatible
with arbitrarily large omitted cofactors and gives no exponent bound.

## Global cost aggregation

For this aggregation, prune every certificate at the alternatives which are
repeated in the actual number (equivalently, require that every retained
internal label is known to be a physical simple row).  This extra condition
is essential: the hypothetical simple cost `v_2(p+1)` at a label which is
actually repeated is not an actual row cost and cannot be charged to the
global budget.

Now apply these realised certificates to any set `I` of distinct
repeated-origin groups.  Their source rows and retained internal simple rows
are physically disjoint.  If the binary exponent is `a`, the total dyadic
cost of all odd rows is `a+1`, so

\[
 \sum_{i\in I}K_i\le a+1.                            \tag{14}
\]

Let `I_+` contain the origins with `r_i=e_i-H_i-h_i>0`.  Summing (11) gives

\[
 \boxed{
 \sum_{i\in I_+}r_i\log s_i
 <(a+1)\log2+log\!\prod_{i\in I_+}V_iU_i
   +|I_+|\log3.
 }                                                    \tag{15}
\]

There are at most `a+1` repeated odd rows, since every repeated source row
costs at least one dyadic unit.  Consequently

\[
 \sum_{i\in I_+}r_i\log s_i
 <(a+1)\log6+log\!\prod_{i\in I_+}V_iU_i.           \tag{16}
\]

The threshold-nine ancestry theorem places every repeated row except the
possible boundary row `3^2` downstream of an actual high binary-funded seed.
Equations (15)--(16) may therefore be applied to realised, pruned
certificates along such an ancestry system without double-counting physical
dyadic cost.  Ancestry supplies neither the required pruning information nor
control of the omitted products; it only prevents interpreting a difficult
repeated group as an autonomous, unfunded component.

## Exact examples and limitation

For `N=90`, the repeated group `3^2 -> 5 -> 3` has
`H=1,h=1,K=2,V=U=O_0=1`.  Equation (9) becomes

\[
 2(3^2+1)<3\cdot1\cdot2^2\cdot3^2.
\]

For Wall's number, the group
`5^4 -> 313 -> 157 -> 79 -> 5` has
`H=3,h=1,K=7,V=U=O_0=1`.  Here all self-return is displayed and
`e-H-h=0`; the inequality correctly gives no further restriction.

The branching factor `14643556198657` in the explicit `257` certificate has
a complete displayed subtree of cost `16`, no displayed self-return and no
internal omission.  Formula (6) gives charge at least
`14643556198657/2^16`, while the exact recursive charge is

\[
 53\cdot83\cdot2719\cdot19=227256739.
\]

This retains almost all of the branching root, but the other direct factors
of `257^e+1` remain in `V`.  It therefore does not turn the conditional path
into a global exclusion.

[`erdos1052-stopping-coverage-self-return-replay.py`](erdos1052-stopping-coverage-self-return-replay.py)
checks the recursive coverage lemma on these exact chains, the source
divisibility of the branching root, and the two known-number instances of
(9).  The replay is arithmetic evidence for the formulas, not a proof of the
general statements.
