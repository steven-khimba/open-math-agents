# A near-power-of-two surrogate for one giant base

This supplements the [selected-forest and cycle argument](erdos1052-dominant-transients.md). A controlled base in that argument
normally means an odd prime whose base-two logarithm is bounded by a fixed
power of \(\log a\), where \(a\) is the binary exponent. Here one actual
base \(P>3\) of the high block is allowed to be much larger, provided
\[
 P^v S=2^A+R,\qquad v\ge1,\qquad S\ \text{odd},\qquad R>0,
\tag{1}
\]
and, for fixed \(\eta,C>0\),
\[
 a^\eta\le A\le a^C,\qquad
 \max(\log_2(S+1),\log_2(R+1))\le(\log a)^C.
\tag{2}
\]
For a primary application \(A=a,\ R=1\), and \(S\) is the cofactor of the
dominant direct seed prime \(P\) in \(2^a+1\).

## Graph and complexity hypotheses

The high block is an actual subset of odd prime-power rows of a unitary
perfect number. All its bases are \(1\bmod 2Q\) for an even \(Q\asymp a\).
Choose one retained internal successor per row when possible and treat a
row with none as a retained sink. Let \(B\) be the total omitted odd bit
mass, and \(r\) the number of rows with a nontrivial omitted factor.
Let \(s_0\) be the number of genuine outside receiving bases, i.e. the
support of binary and other genuine external inputs to the block.
These differ from omitted-supported inputs inside the block.

For a concrete regime, assume \(s_0\) bounded, the other genuine
receiving bases have polynomial-logarithmic bit heights, and
\[
 B=o((\log a)^2/\log\log a).
\tag{3}
\]
The graph induction can equivalently be used whenever its usual
complexity bound makes all ordinary controlled logarithm parameters
\(a^{o(1)}\) and its initial-anchor logarithmic forms have the same
subpower size. Under (3), taking the union of retained forward
trajectories of genuine receiving bases as the core gives this directly:
noncore components have at most \(B+1\) rows and supply only
\(O(B+1)\) outside bits into the core; unknown merges and cycle entrances
are charged only to at most \(s_0\) genuine trajectories. The number
of branch peels is at most \(r\le B/\log_2(Q+1)
=o(\log a/\log\log a)\). The base-height induction costs a fixed number
of polynomial-log factors, and the longest subsequent sequence of
peels costs a factor
\[
 (\log a)^{O(r+1)}=a^{o(1)}
\]
in frontier bit height. Mark the specified surrogate vertex when it is present, even if it is saturated. This splits at most one spine and adds at most one mark. Outside the core, the input and size bounds are both \(O(B+1)\) in bits and rows, respectively. The selected-tree and cycle height estimates then bound every full row there by \(O(B+1)\) bits, so a giant base must lie in the core.

If \(P\) is a direct seed factor and belongs to the high block, then it
is actually genuinely externally fed from the binary row, so it is
already a source mark. If the high block is the **residual block** outside
the binary simple forest, this only applies when \(P\) is a repeated
row: a simple \(P\) belongs to that binary forest and is not a residual
vertex. If \(P\) does not belong to the block, receipt support of the
block does not contain \(P\), and the surrogate cannot be used to
pretend that an arbitrary prime paid by the outside row \(P\) is small.
A separately derived surrogate for an actual landing base can be used
instead, as described below.

## Error and effective threshold

Equation (1) gives
\[
 v\log P=A\log2-\log S+\eta_0,\qquad
 0<\eta_0=\log(1+R2^{-A})\le R2^{-A}.
\tag{4}
\]
In every form containing \(\log P\), multiply by \(v\) and replace
\(v\log P\) by \(A\log2-\log S\). The coefficients before and after the
replacement are bounded by a fixed power of \(a\). Indeed all full row
heights and retained lengths have the usual \(O(a+B)\) bound from the
exact cut and selected graph, since the total true outside input is
bounded by \(2^{|K|}D_{\rm all}\). Also \(v=O(A+\log(R+1))\), since
\(P\ge3\). Thus the error in a replaced form is
\[
O(a^{C_1}R2^{-A}).
\tag{5}
\]
A nonzero replaced form has Matveev lower bound
\(\exp(-a^{o(1)})\). For the bounded-base merge, anchor, and endpoint
forms the loss is even polynomial in \(\log a\); for a backward peel
the additional frontier bit height is at most \(a^{o(1)}\) as just
explained. All dimensions except the anchor dimension are bounded,
and the anchor dimension is bounded by the number of genuinely fed
trajectories.

These comparisons are effective. Choose, for example, any fixed
\(0<\delta<\eta/4\). Once \(a\) is large enough that the inductive
frontier bit-height bound is at most \(a^\delta\), all logarithmic factors
not belonging to that frontier are polynomial-logarithmic, so the
Matveev exponent loss is at most \(a^{2\delta}\) after further increasing
the threshold. On increasing it again,
\(a^{C_1}R2^{-A}<\tfrac12\exp(-a^{2\delta})\).
Each original form therefore inherits at least half the lower bound of
its nonzero replaced form. The frontier bound is propagated by the
original polynomial-log multiplier per peel, so this is a genuine
induction, not an assumption about the unseen frontier.

The base is genuinely giant under (1)–(2). Applying the three-log
rational estimate directly to the positive form (4) gives
\[
 (1+\log P)(1+\log S)\log(a+2)\gg A-\log_2 R.
\]
Thus \(\log P\ge a^{\eta-o(1)}\), independently of any cyclotomic-order
classification of \(P\).

## Nonvanishing of every replaced form

1. **Two-spine merge.** If the giant head occurs, orient the eliminated
   form so that it has positive coefficient:
   \[
   u_2(e_1\log P-L_1\log2-\log D_1)
   -u_1(e_2\log p-L_2\log2-\log D_2).
   \]
   The other head \(p\ne P\) is an ordinary controlled odd prime.
   If the replaced form vanishes, comparing valuations at \(p\) gives
   \[
   0=-u_2e_1v_p(S)-u_2v v_p(D_1)
      -u_1v e_2+u_1v v_p(D_2).
   \]
   Hence \(p^{e_2}\le D_2\), impossible because the second affine spine has
   \(p^{e_2}=2^{L_2}D_2 q^{u_2}-W_2\), with
   \(0<W_2<2^{L_2}D_2\) and \(q^{u_2}\ge3\).
   The argument is unchanged if two coefficients or integer bases happen
   to coincide, since it is an actual prime-valuation calculation.

2. **Cycle anchor.** In the combined anchor form the logarithms of
   incoming transient head powers all occur negatively. If \(P\) occurs
   here, replacing according to (4) makes the already strictly positive
   form larger after multiplication by \(v\). The upper bound for
   this replaced form adds only (5), which is negligible at the
   Matveev threshold. If \(P\) is already a cycle entrance, it is a
   controlled surrogate anchor and this initial form need not be used.

3. **Known-endpoint inverse.** The original form
   \[
      \log(2^L D q^u/p^e)>0
   \]
   is positive from the affine subtraction. If \(p=P\ne q\), the
   replacement increases it, so it cannot vanish. If \(q=P\ne p\),
   substituted vanishing, on taking \(p\)-valuation, would give
   \(e=v_p(D)-(u/v)v_p(S)\le v_p(D)\), again impossible in the affine
   equation for \(p^e\). If \(p=q=P\), a nontrivial equal-base spine can
   only be the entire selected cycle from one unsaturated entrance back
   to itself. It has \(e>u\), so the combined coefficient of \(\log P\)
   is negative and replacement again increases the positive form.
   Even if an extra saturated mark were inserted in a cycle, an equal-base
   arc with \(e=u\) instead has the positive form \(L\log2+\log D\)
   and needs no replacement.

4. **Peeling backwards from head \(P\).** An ordinary peel uses the
   positive form
   \[
      e\log P-n\log2-\log D_*-\log W>0,
   \]
   whose size comes from the exact affine error plus one. If its
   replaced version were zero, then
   \[
     2^{eA}= S^e(2^n D_* W)^v .
   \]
   The odd valuations force \(S=D_*=1\) and \(W\) a power of two.
   The remaining affine head is then fully pure and gives
   \(P^e-1=2^nW\) exactly. For \(P>3\), an odd prime power one greater
   than a power of two must have exponent one: if \(e>1\) is odd, the
   geometric factor in \(P^e-1\) is odd and nontrivial; if \(e\) is
   even, \(P^{e/2}-1\) and \(P^{e/2}+1\) must both be powers of two
   differing by two, giving only \(P=3,e=2\). Thus \(e=1\) and \(P\)
   is a Fermat prime. Indeed \(P-1=2^c\) with \(c\) a power of two,
   since an odd factor in \(c\) would factor \(2^c+1\).
   But \(c\ge2\) and the first pure high edge from \(P\) would retain
   the whole odd successor \(2^{c-1}+1\), divisible by 3. No such
   successor can be a power of a base \(1\bmod 2Q\) with even \(Q\ge2\).
   This contradicts the actual edge and rules out substituted
   vanishing, including on the terminal fully pure segment.

No other logarithmic form is introduced by the graph reductions.
Therefore all ordinary marked bases are still controlled, and every
spine length and every transported bit height is \(a^{o(1)}\).

## Exclusion and a descendant variant

If \(P\) belongs to the high block and is a retained sink, then
\(B\ge\log_2P-1\), contradicting (3). Otherwise \(P\) is a mark, and its
outgoing spine has known or controlled-surrogate endpoint. The direct
inverse form bounds the size in bits of its selected terminal input.
The backward peel then bounds the bit height of \(P^e-1\) by \(a^{o(1)}\).
This contradicts \(\log P\ge a^{\eta-o(1)}\). Thus the giant actual base
cannot occur in such a high block under the stated small-secondary
conditions.

A simple direct seed can pass a surrogate to a residual landing base
under an additional path hypothesis. If \(P\) is simple then its seed
multiplicity is one. Suppose a selected spine of \(L\) high simple
steps starts at \(P=(2^a+1)/S\) and first lands at a repeated base \(q\),
transporting \(q^u\). Its exact affine balance is
\(P=2^L D q^u-W\), \(0<W<2^L D\). If \(L\le a\), then
\[
(SD)q^u=2^{a-L}+\frac{1+S W}{2^L}.
\]
The correction is a positive integer, because the left side and first
term are integers, and it is \(<SD+1\). Hence if the path's omitted
mass and original cofactor are polynomial-logarithmic and \(a-L\)
is at least a fixed power of \(a\), the actual residual landing base
\(q\) satisfies (1)–(2). This is a separate derivation; the presence
of a giant simple seed outside the residual block alone does not give
the corresponding conclusion about arbitrary residual receiving bases.
