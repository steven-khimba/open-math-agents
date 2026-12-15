# Review of the universal subcut idea

## Verdict

The subcut identity and shortfall bounds are correct. In the simple-closing predecessor they force polynomial-scale incoming circulation into every removed high set containing the unique supplier of the closing prime. The polynomial conclusion uses `k<=s+1` and `2^s<M`; without that dyadic-cost bound, only `2^uR`, rather than `R`, is controlled.

## Exact cut

Let

\[
 {2^sp\over O}=1-{d\over O},\qquad O=2^sp+d,qquad d\le M,
\]

be the half-abundance of the predecessor `J`. Let `H` contain the unique supplier of `p`, and put `K=J\setminus H`. The only odd output of `J` was `p`, and it disappears with its supplier. Hence in the reduced cut

\[
 {1\over2}A(K)={2^uR\over L},
\]

`R` is exactly the product of packets from `K` into `H`. Input and output supports are bases of disjoint row sets, so there is no odd cancellation between them.

If `delta'=1-2^uR/L`, then

\[
 \delta'=1-{1-d/O\over A(H)}
 \le {M\over p}+\sum_{x\in H}{1\over x+1}.
\]

The reduced positive defect has numerator at least one, whence

\[
 L\ge1/\delta',\qquad
 2^uR=(1-\delta')L\ge1/\delta'-1,
\]

and

\[
 R\ge{1/\delta'-1\over2^u}.
\]

## High-threshold consequence

If every row of `H` is at least `X<=p`, then

\[
 |H|\le k\le s+1,qquad u\le s,qquad 2^s<M,
\]

so

\[
 \delta'\le {M+s+1\over X}
 \ll {M+\log(2M)\over X}.
\]

For `X` above a suitable polynomial in `M`,

\[
 2^uR\gg {X\over M+\log(2M)},
 \qquad
 R\gg {X\over M(M+\log(2M))}.
\]

Thus `X/poly(M)` odd repayment is justified in this predecessor. For an arbitrary cut with uncontrolled `u`, only the first, dyadically weighted bound survives.

Take `H` to be an upper set in full-row value. Every packet from a lower row `y<X` into `H` lands at a repeated row: an odd divisor `q` of `y+1` is smaller than `X`, so a simple row at `q` would also lie below `X`. Consequently

\[
 \sum_{q^e\in H}v_q(R)\log_2q
 \ge\log_2X-O(\log M).
\]

Since the lower set has only `O(log M)` rows, some lower physical row pays at least the corresponding `O(log M)` average into high repeated columns. Each high recipient satisfies `e log_2q>=log_2X`.

Nested upper sets therefore have a boundary lower bound at every sufficiently high threshold. The same packet may cross several thresholds, so these inequalities cannot simply be summed without weighted crossing bookkeeping.

Arbitrary further large rows may be included in `H`; their price is only their reciprocal abundance loss. Containing the unique supplier of `p` is essential, since otherwise the original outside packet `p` remains in the numerator.
