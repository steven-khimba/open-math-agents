# Entropy equality does not straighten the descending half branch

Use only the unconditional flow inequality and equality model of
[Entropy](Entropy.md). The conclusion is negative. Even exact equality of
the cut staircase and supplier entropy does not force the branch descending
from the peak to its half-height supplier to leave the peak directly. A
macroscopic intermediate branching row is invisible to both quantities.

This is a statement about what entropy equality can prove. The construction
below is an abstract balanced flow, not a unitary perfect number.

## An exact insertion into the sharp flow

Normalise the peak height to one. In the sharp example of Entropy, let

\[
 P=1,\qquad L_j=2^{-j}\quad(1\leq j\leq k).
\]

Each \(L_j\) pays its whole height to \(P\), and \(P\) pays the same
height back to \(L_j\). The missing mass \(2^{-k}\) enters \(P\) from the
external source. Thus every column is filled, every odd row except the peak
has zero loss, and the peak loss is \(2^{-k}\). The only column with more
than one supplier is \(P\), so

\[
 E=H\,\operatorname {Ent}(2^{-1},2^{-2},\ldots ,2^{-k},2^{-k})
   =2H-o(H).
\]

Its cut function is the dyadic staircase.

Now add a row \(R\) of height \(3/4\). Remove the two descending payments

\[
 P\longrightarrow L_1\quad(1/2),qquad
 P\longrightarrow L_2\quad(1/4),
\]

and replace them by

\[
 P\longrightarrow R\quad(3/4),qquad
 R\longrightarrow L_1\quad(1/2),qquad
 R\longrightarrow L_2\quad(1/4).                \tag{1}
\]

Keep every upward payment \(L_j\to P\) unchanged.

All row and column sums are unchanged. The new column \(R\) has the single
supplier \(P\), while \(L_1,L_2\) still each have one supplier. The
supplier distribution at \(P\) is unchanged. Hence the weighted supplier
entropy is exactly unchanged.

The entering cut function is also exactly unchanged. Every new edge in (1)
is downward. When its target belongs to a height suffix, its source belongs
to that suffix as well, so it never enters the suffix from outside. The
upward edges, which determine the entering staircase, were not changed.

Nevertheless the half branch is now

\[
 P\longrightarrow R\longrightarrow L_1\longrightarrow P,
\]

and the intermediate row has height \(3/4\). Relative to the selected
half payment, its other output has height \(1/4\), which is a macroscopic
intermediate coefficient rather than \(o(H)\).

The strict odd-row loss in an arithmetic payment graph does not repair this
flow argument. As in the sharpness discussion of Entropy, one can perturb
the balanced model by vanishing losses and external inputs. The normalised
loss and the entropy change then tend to zero.

## The general freedom

The insertion is not special to \(3/4=1/2+1/4\). Take any collection of
descending children of total height \(r\). Replace their separate payments
from a parent by one payment of height \(r\) into a new row, then let that
row pay the original children. Every affected child and the new row still
has one supplier. Row sums, column sums, entering cuts and supplier entropy
are preserved.

Iterating inserts an arbitrary aggregation tree on the descending side of
the peak. Its internal heights can occupy the whole interval between
\(1/2\) and \(1\). Thus even the full dyadic cut staircase contains no
information about where the half branch sheds its other half.

## Exact balance identity on a proposed branch

Suppose nevertheless that a genuine payment branch is given,

\[
 V_0=P\longrightarrow V_1\longrightarrow\cdots\longrightarrow V_d=S,
\]

where the selected payment into \(V_{i+1}\) fills that target up to
\(o(H)\), uniformly along the branch. Section 1, item 3 of EntropyGap then
makes the sum of all remaining inputs along the positive-height branch
\(o(H)\). Let \(b_iH\) be the total logarithmic weight of the other odd
outputs of \(V_i\), and let \(h_iH\) be its height. Total odd-row loss is
also \(o(H)\) under entropy equality. The exact row and column balances
therefore give

\[
 h_i-h_{i+1}=b_i+o(1)
\]

after summing over the branch, with a total rather than merely pointwise
error. If \(h_0\to1\) and \(h_d\to1/2\), then

\[
 \sum_{i<d} b_i=1/2+o(1).                         \tag{2}
\]

Direct departure from the peak would mean that essentially all the mass in
(2) is shed at \(V_0\). Negligible intermediate coefficients would mean
\(\sum_{1\leq i<d}b_i=o(1)\). Entropy equality supplies only (2). It does
not concentrate this mass at the peak, because outputs to single-supplier
columns contribute zero supplier entropy. Construction (1) puts \(1/4\)
of it at the intermediate row.

## What remains true unconditionally

Section 1 of [EntropyGap](EntropyGap.md) does give useful local facts. A
substantial downward payment into a positive-height target fills that
target up to \(o(H)\). Individually vanishing extra inputs into such targets
have vanishing total. Consequently a branch already known to stay on one
height plateau can be compressed across that plateau with total
subexponential incoming factors.

What it does not do is prevent a descending row from sending the lost
height to other single-supplier children. That side output is precisely the
coefficient mass in (2). The cut staircase records only flow entering a
height suffix. It is blind to how a row already inside the suffix distributes
flow downwards.

There is a second, earlier obstruction. Without the conditional
no-large-upward-edge result in section 2 of EntropyGap, the staircase does
not by itself identify a common peak receiver, a half payment into it, or a
return path from the peak. Interior upward whole payments remain possible.
Thus neither existence of the half branch nor directness of its descent
follows from unconditional entropy equality.

Any arithmetic proof of directness needs a new input that charges
macroscopic branching on a descending row. Equivalent targets would be:

1. show that the total side output at all non-peak rows of the half branch
   is \(o(H)\), or
2. show that an intermediate row splitting into two macroscopic prime-power
   payments has a uniform arithmetic cost.

Neither statement is a consequence of the present entropy or cut
inequalities. The latter is the precise missing lemma.
