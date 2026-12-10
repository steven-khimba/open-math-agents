# Direct supply from an odd least origin forces a low non-Mersenne base

Consider the remaining width-nine fixed core with two repeated bases
`p<q`.  Suppose the least repeated row `p^e` has odd exponent and supplies
`q` directly.  If all three simple rows are already supplied by `p`, then
the row at `q` has just one available odd recipient, namely `p`.

**Lemma.**  In this saturated direct configuration, both repeated rows are
low.  In particular

\[
 p\equiv1\pmod4,
\]

so `p` is not a Mersenne prime.

**Proof.**  The direct factor `q\mid p^e+1` gives an arrow `p\to q`.
Since the three simple receiving capacities have all been used by the
factors of `p^e+1`, the only odd factor that the row at `q` can emit is
`p`; its successor therefore gives the arrow `q\to p`.

If the row at `p` were high, it would have odd exponent and base
`3\bmod4`.  The high-row reciprocity lemma says that a high row cannot
return supply to a donor of its base: applied to the incoming edge
`q\to p`, it forbids `p\to q`.  This contradicts direct supply.  Thus
the row at `p` is low.  The same argument with the direct edge as the
incoming edge at `q` shows that `q` cannot be high either, because its
only odd output is the returning factor `p`.  Since `e` is odd, the
dyadic cost at `p` is
`v_2(p+1)`, which is one exactly when `p\equiv1\pmod4`.

An odd Mersenne prime is `3\bmod4` (including `3`), so the final
assertion follows. \(\square\)

## The receiving exponent is even

In fact the exponent `f` at `q` is even.  If it were odd, the just-proved
low condition at `q` would give `q\equiv1\pmod4`.  But an odd-exponent
row with just one odd recipient must have Mersenne base: an odd factor in
the baseline `q+1` would be the sole recipient `p`, while a primitive
factor of the alternating quotient is a distinct recipient (the two have
different orders).  No Mersenne prime is `1\pmod4`.  This is a
contradiction.

Consequently the singleton equation at `q` has the form

\[
 q^f+1=2p^h,\qquad f\ge2. \tag{1}
\]

The standard primitive-layer count makes `f` a power of two.  The needed
restriction on `X^2+1=2Y^h` is the classical Størmer--Ljunggren split:
Størmer excludes an odd exponent at least three, while Ljunggren's
quartic theorem leaves only `(X,Y)=(239,13)` when `4\mid h`.  Thus
`h\le2`, apart from `(q^{f/2},p,h)=(239,13,4)`.  These statements are
recorded together as Lemmas 1--2 in [Zhang, *On Terai's
conjecture*](https://www.jstage.jst.go.jp/article/kodaimath/41/2/41_413/_pdf/-char/en).
That exception is itself impossible here:
direct supply would require `\operatorname{ord}_{239}(13)=238`, hence
`119\mid e`; but the baseline factor `7\mid13+1` would then also divide
the alternating quotient by LTE, exceeding the unit receiving capacity
at the simple base `7`.  Here `h=1` is impossible because (1) would give
`q^f=2p-1<q`; away from the exception, this leaves

\[
 f=2,\qquad q^2+1=2p^2. \tag{2}
\]

Indeed `h=2` and `p<q` imply `q^f<2q^2`, hence `f=2`.  Thus every
non-exceptional saturated direct odd configuration is constrained to a
prime solution of the negative Pell equation (2), in addition to the
primitive-layer restriction on `e` below.

## Pell residues and the baseline count

Every odd baseline factor `s\mid p+1` is a simple base below `p`.
All simple receiving capacities have already been used by the row at
`p`, so `s+1` cannot have an odd fixed recipient: both `p,q` exceed
`s+1`.  Since the fixed core is closed, `s+1` is a power of two.  Thus
every baseline simple base is Mersenne.  Let `B` be their number.

There are two residue cases in (2).  If `q\equiv1\pmod4`, then
`p^e\equiv-1\pmod q` with odd `e` makes `(p/q)=1`.  Quadratic
reciprocity and `q^2\equiv-1\pmod p` say that the order-four residue
`q` is a square modulo `p`, so `p\equiv1\pmod8`.  Since
`(p+1)/2\equiv1\pmod4` and every Mersenne baseline prime is
`-1\pmod4`, `B` is even.  It is positive and at most three, hence

\[
 B=2,\qquad \tau(e)-1\le4-B=2,\qquad e\in\{r,r^2\}.
\]

If instead `q\equiv3\pmod4`, the same calculation gives
`(p/q)=(q/p)=-1`, hence `p\equiv5\pmod8`.  In this case `B` is odd:
`B=1` leaves the earlier `\tau(e)\le4` restriction, while `B=3`
forces `e` prime.  This branch is not eliminated by the residue count.

### An additional necessary condition in the `q=1\pmod4` branch

With `B=2`, write `s` for the unique nonbaseline simple base.  Capacity
at `q` and (2) give

\[
 H_e(p)=q^u s,\qquad s+1=2^k p^v q^w,\qquad u+w\le2.
\]

If `v>0`, reduction modulo `p` gives `q^u\equiv-1\pmod p`.  Since
`q` has order four modulo `p`, this forces `u=2`, and then `w=0`.
In particular `p^e\equiv-1\pmod {q^2}`.  Squaring and using
`2p^2\equiv1\pmod {q^2}` from (2) yields

\[
 2^e\equiv1\pmod {q^2}.
\]

Moreover `q\nmid e`: for `e=r` or `r^2`, taking `r=q` would make every
nontrivial primitive layer have order divisible by `q`, impossible for
the recipient base `q` itself (whose multiplicative group has order
`q-1`).  Therefore the displayed congruence makes `q` a base-two
Wieferich prime.  This is a necessary condition only; the `v=0` case
and the non-Wieferich alternative are not excluded here.

## Exact Pell screen and closure

The [width-nine core](erdos1052-width9-two-three-repeats.md) gives the
effective bound `p\le10^{13}` for the least repeated base.  All positive
solutions of (2) are generated from `(q,p)=(1,1)` by

\[
 (q,p)\longmapsto(3q+4p,\;2q+3p).
\]

The exact recurrence and deterministic trial-division check in
`experiments/w9_direct_odd_saturation.py` finds precisely the prime
pairs below that bound:

\[
 (p,q)=(5,7),\quad(29,41),\quad
 (44560482149,63018038201).
\]

For the latter two, `q\equiv1\pmod4` but `p\equiv5\pmod8`.  Their
quadratic character is `(p/q)=-1`, whereas a direct factor
`p^e\equiv-1\pmod q` with odd `e` and `q\equiv1\pmod4` requires
`(p/q)=1`, as in the preceding residue argument.  They are therefore
impossible.

For `(p,q)=(5,7)`, the order is `\operatorname{ord}_7(5)=6`, so direct
supply with odd exponent forces `3\mid e`.  The baseline simple prime
`3\mid5+1` then has

\[
 v_3(5^e+1)=v_3(5+1)+v_3(e)\ge2
\]

by odd LTE, contradicting its unit simple receiving capacity.  Thus no
saturated direct configuration with odd least exponent survives.

## Consequence for primitive-layer accounting

The odd part of `p+1` is nontrivial.  Every distinct odd prime factor of
it is a simple recipient below `p`, hence is distinct from `q`; it also
cannot occur in the alternating quotient, because that would exceed the
simple receiving capacity.  Let `B\ge1` be the number of such baseline
simple bases.  There are only `4-B` available higher-order recipients
(the other repeated base plus the remaining simple bases).  Therefore,
if `e` is odd,

\[
 \tau(e)-1\le4-B\le3,
 \qquad\text{so}\qquad \tau(e)\le4.
\]

Before the exact Pell closure, the saturated direct odd branch has odd exponent shape only
`r`, `r^2`, `r^3`, or `rs` (odd primes `r,s`), apart from the vacuous
`e=1` case, which is not a repeated row.  The Pell screen above now
eliminates every such shape.

The reciprocity input is the first bullet of
`erdos1052-k3-all-repeated-exclusion.md`; the capacity convention and
the width-nine cost setting are in `erdos1052-width9-two-three-repeats.md`.
