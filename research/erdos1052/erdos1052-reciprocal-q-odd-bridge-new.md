# The reciprocal feeder admits an odd repeated bridge

The forward closure of a phase-forced `257` or `65537` origin cannot pay the
reciprocal feeder column directly: those Fermat rows have exponent divisible
by eight, whereas every donor to `q=225503` must have odd exponent.  This
parity obstruction does not exclude intersection of the closure with the
reciprocal block.  There is an exact odd repeated row which pays `q` once and
hits none of the block's already saturated columns.

## Every donor to `q` has odd exponent

The feeder is simple and the ten-row block leaves exactly its unit column
unfilled.  If a row `p^e` pays it in a hypothetical completion, then

\[
 q\mid p^e+1,
 \qquad q=225503,
 \qquad q-1=2\cdot137\cdot823.                      \tag{1}
\]

Writing `\operatorname{ord}_q(p)=2m`, the condition `p^e\equiv-1\pmod q`
gives

\[
 m\mid e,
 \qquad e/m\text{ odd},
 \qquad m\mid137\cdot823.                           \tag{2}
\]

In particular `e` is odd.  A forced Fermat row, whose exponent is divisible
by eight, cannot be this donor.

The `3`-column of the reciprocal block is already full.  Since `e` is odd,
a donor base `p\equiv2\pmod3` would also have
`3\mid p^e+1`, overfilling that column.  The base `3` itself is already a
fixed row of the block.  Hence every new donor satisfies

\[
 p\equiv1\pmod3.                                    \tag{3}
\]

These are necessary final-edge conditions, not an exclusion.

## An exact collision-free final bridge

Take

\[
 p=13,
 \qquad e=823.
\]

Then

\[
 \operatorname{ord}_{225503}(13)=1646=2\cdot823,
 \qquad
 v_{225503}(13^{823}+1)=1.                          \tag{4}
\]

Thus the row `13^{823}` supplies exactly the missing unit at `q`.  Its
dyadic cost is one, because `e` is odd and

\[
 v_2(13^{823}+1)=v_2(13+1)=1.                       \tag{5}
\]

Direct modular checks show

\[
 b\nmid13^{823}+1
 \quad\text{for}\quad
 b\in\{3,5,29,271,16493,17,2749,11,521\}.           \tag{6}
\]

These are precisely the already filled bases of the reciprocal block other
than `q`.  Therefore this final bridge creates no local column collision.

The bridge does carry a large upstream funding burden. Since

\[
 \operatorname{ord}_{13}(2)=12,
\]

the binary seed contains `13` only in phases `a\equiv6\pmod{12}`, which
have `v_2(a)=1`. Every phase surviving the reciprocal Fermat barrier has
`v_2(a)\ge3`, so it supplies no copy of `13`. Consequently all `823` input
copies required by the row `13^{823}` must come from odd rows.

## What remains open

The row is not a completion. Its `13`-column needs `823` odd-row input
copies, and the cofactor

\[
 \frac{13^{823}+1}{2\cdot225503}
\]

has `3027` bits and introduces further receiving columns.  No claim is made
that a forced Fermat closure can fund the `13`-column or close those outputs.

The example proves a precise limitation: the intersection branch in the
forward-closure abundance theorem cannot be eliminated using only the parity
of the Fermat exponent, the order of the final feeder, and collisions with
the reciprocal block's saturated columns.  A successful obstruction must
control the ancestry of `13^{823}` or its additional successor factors.

[`erdos1052-reciprocal-q-odd-bridge-replay.py`](erdos1052-reciprocal-q-odd-bridge-replay.py)
checks every primality, order, valuation, cost, collision, and bit-length
statement above without factoring the large cofactor.
