# The third layer in the exceptional two-path configuration

Assume the exceptional alternative (7) of [Top64](Top64.md). Continue to
measure logarithms in units \(H=A/2\). Thus

\[
 s=\frac12,\qquad d=\frac12,\qquad b=0,
 \qquad x=2u-1,qquad \frac12\leq u\leq\frac23.       \tag{1}
\]

This note applies the next layer \(t=1/4\) from
[Layers64](Layers64.md). It gives a sharp attachment dichotomy and removes
an open interval of the exceptional parameter, provided the third-layer
attachment is made to the already identified two-layer configuration. The
remaining issue is that an additional row near height \(1/2\) can mediate
the attachment. That containment step is not yet proved.

## The exceptional ledger

Use the two legs and common segment of Top64 and
[Theta64](Theta64.md). Call the \(y\)-leg, ending in \(D\), the long leg,
and the \(z\)-leg, ending in \(r\), the short leg. The common segment runs
from the merge \(X\) back to the split \(Z\). In the exceptional case the
normalised budgets are

| location | extra incoming factors | side multipliers |
| --- | ---: | ---: |
| long leg | \(\log P/H=x=2u-1\) | \(\log a/H=b=0\) |
| short leg | \(\log I/H=u-1/2\) | \(\log m/H=s-1/2=0\) |
| common segment | \(\log Q/H=2-3u\) | \(\log(lC)/H=d=1/2\) |

The incoming column sums add to \(1/2\), as they must:

\[
 (2u-1)+(u-1/2)+(2-3u)=1/2.                    \tag{2}
\]

Likewise all macroscopic side-output mass of the selected configuration is
on the common segment. The two legs have only \(o(H)\) side multipliers.

At the third layer, Layers64 selects a physical output \(z_3\) and a
physical input \(r_3\), with limiting weights

\[
 \frac14\leq w=\frac{\log z_3}{H}\leq\frac12,
 \qquad
 \frac14\leq v=\frac{\log r_3}{H}\leq\frac12.       \tag{3}
\]

The exterior path from \(z_3\) to \(r_3\) has extra-input budget
\(v-1/4\) and side-multiplier budget \(w-1/4\).

## Conditional attachment localisation

Assume first that the source and target of the two payments in (3) are rows
of the identified two-layer configuration, allowing a negligible chain at
either end. Then the output source lies on the common segment. Indeed a
physical output of weight at least \(1/4-o(1)\) cannot divide either \(a\)
or \(m\), whose logarithms are \(o(H)\). It must divide the common side
product \(lC\).

The input cannot land on the short leg, because

\[
 u-1/2\leq1/6<1/4.                                \tag{4}
\]

It can land on the long leg only if

\[
 2u-1\geq1/4,quad\hbox{that is }u\geq5/8,         \tag{5}
\]

and it can land on the common segment only if

\[
 2-3u\geq1/4,quad\hbox{that is }u\leq7/12.        \tag{6}
\]

Consequently the direct-attachment case satisfies the strict dichotomy

\[
 \boxed{\ 1/2\leq u\leq7/12\ }
 \qquad\hbox{or}\qquad
 \boxed{\ 5/8\leq u\leq2/3\ }.                   \tag{7}
\]

The interval

\[
 7/12<u<5/8                                             \tag{8}
\]

is impossible. In the first interval the third input must land on the
common segment. In the second it must land on the long leg. This sharpens
the final paragraph of Top64, which only located a quarter-sized input on
the common segment when \(u<5/8\).

The proof uses an individual physical payment, not a grouped product. A
payment of weight at least \(1/4-o(1)\) must divide one of the three
displayed extra products according to its target row, so the aggregate
budgets above apply directly.

## What the common segment creates

In the lower interval of (7), both endpoints of the third exterior path
attach to the common segment. Orient that segment from \(X\) to \(Z\). Let
\(O\) be the source of \(z_3\) and \(R\) the target of \(r_3\). The exterior
path is directed from \(O\) to \(R\).

There are two topological cases.

1. If \(R\) precedes \(O\) on the common segment, the segment from \(R\)
   to \(O\), together with the exterior path, is a physical cycle.
2. If \(O\) precedes \(R\), a return from \(R\) runs to \(Z\), follows
   either the long or short leg from \(Z\) to \(X\), then follows the common
   segment from \(X\) to \(O\). Thus there are two return cycles which
   differ exactly on the two legs.

The second case is a genuine theta graph. It is tempting to add the two
return-path gains from [Split63](Split63.md). That addition is not valid as
written. The two cycles share the exterior path and both common-segment
tails. Split63's multiple-path inequality requires internally disjoint
return paths after the unrestricted closing row is removed. Contracting the
shared tails moves their extra and side products into coefficients, and
those products can have positive heights \(2-3u\) and \(1/2\). The required
\(o(H)\) coefficient budget is then lost.

In the upper interval of (7), the third input lands on the long leg and the
third output still leaves the common segment. The resulting return cycle
uses a suffix of the long leg and a prefix of the common segment. There is
no second directed return through the short leg because reaching it would
require moving backwards from the attachment point to the split.

## Relation with the exceptional gcd

Top64 also proves

\[
 \frac{\log\gcd(R,IS)}H=2u-1+o(1).                \tag{9}
\]

Since

\[
 \frac{\log(IS)}H=(u-1/2)+(u-1/2)=2u-1,
\]

equation (9) says that \(R\) and \(IS\) agree up to
subexponential cofactors. This does not conflict with the third-layer
ledger. In the lower interval the new input divides \(Q\), which is outside
both \(R\) and \(IS\). In the upper interval it divides \(P\), while (9)
concerns the additive term \(R\) and the other leg. No proved coprimality
transfers the new factor into (9).

This explains why the common segment alone does not yet turn the exceptional
gcd into a contradiction. A useful next lemma would show that a third path
entering the long leg forces its input base to divide the dominant part of
\(R\), or that a common-segment chord produces a second reduced fraction for
the same prefix ratio. Neither follows from the present composition
identities.

## The containment obstruction

At scale \(1/4\), the contracted core contains every row of height at least
\(1/2-o(1)\). The two-layer configuration contains all rows already selected
by the first two layers, but Top64 does not prove that no additional
half-height row remains in this larger core.

Such a row can receive a macroscopic factor ultimately leaving the common
segment, then pass a quarter-sized payment onward before the selected third
exterior path begins. Dually, the third input can first land at an additional
core row and only later merge into one of the three displayed extra products.
The cut staircase sees the aggregate quarter flow but not the precise
attachment row. This is the same descending aggregation freedom isolated in
[Descent63](Descent63.md).

Therefore (7)--(8) are unconditional once direct attachment, or attachment
through a chain with total extra and side factors \(o(H)\), is established.
Without that containment lemma the rigorous conclusion is a dichotomy:

* either the third layer attaches to the selected configuration and obeys
  (7), excluding (8), or
* there is an additional half-height core row carrying a macroscopic cross
  payment between the common-segment output mass and the third path.

The second alternative is itself useful structural information, but it is
not excluded by Layers64 or Top64.

## Remaining target

The most direct next statement would be:

> Every row of the \(t=1/4\) core outside the first-two-layer theta graph
> has total cross-payment to that graph \(o(H)\).

The subset input bound would then remove the outside rows, because the
selected graph already uses the quarter cut budget. The attachment
dichotomy (7) would become unconditional. After that, the unresolved cases
are a common-segment chord for \(u\leq7/12\) and a common-to-long-leg chord
for \(u\geq5/8\). Excluding either requires a shared-segment version of the
two-defect argument, not another cut count.
