# Exact-once mass localises the high closure

## Result

Assume the full abc theorem used by the existing Erdős 1052 reduction.
Let

\[
 S=2^a+1,
 \qquad
 U=\prod_{\substack{v_q(S)=1\\q\nmid a}}q.
\]

The experiment 9 argument gives

\[
 \log _2 U=a-o(a).                                      \tag{1}
\]

Put

\[
 Y=2^{\sqrt{\log _2a}},\qquad X=Y^2,
\]

and let `R` be the product of the primes in `U` exceeding `Y`.  The
elementary seed-multiplicity bound

\[
 \Omega(2^a+1)=O(a/\log a)
\]

shows that the discarded factors have logarithmic mass at most

\[
 \Omega(S)\log _2Y=O(a/\sqrt{\log a})=o(a).
\]

Consequently

\[
 \boxed{\log _2R=a-o(a).}                              \tag{2}
\]

Every prime in `R` occurs in one cyclotomic layer, occurs there exactly
once, and is outside the multiplier-collision support.  Thus (2) combines
the cyclotomic collision bound with the exact-once mass estimate without
counting any seed valuation twice.

## High-closure saturation theorem

Split the primes of `R` according to their physical exponent in the
unitary perfect number.  Starting from the simple primes, retain their
complete simple descendant forests and stop each branch at its first
repeated row.  Call this forest `F`, its dyadic cost `C_F`, and its repeated
output `D_F`.

Every repeated prime in `R` receives exactly one copy directly from the
binary row.  Its physical row exceeds `X`, since its exponent is at least
two and its base exceeds `Y`.  Also retain the repeated rows above `X`
funded by `D_F`.  From all these high repeated rows, follow every physical
odd recipient recursively, stopping only when a repeated row of value at
most `X` is reached.  Let the resulting fixed point be `H_X`, with dyadic
cost `C_H`.

Then

\[
 \boxed{C_F+C_H>\log _2R-B_X,}                         \tag{3}
\]

where

\[
 B_X=\sum_{q^{e_q}\le X,\ e_q\ge2}e_q\log _2q
 \le\sqrt X\log _2X.
\]

For the chosen `X`, this error is

\[
 B_X\le 2^{\sqrt{\log _2a}}\,2\sqrt{\log _2a}=o(a).
\]

Equations (2)--(3) therefore give the new localisation

\[
 \boxed{C_F+C_H=a-o(a).}                               \tag{4}
\]

Since the total dyadic cost of all odd rows is `a+1`, every odd row outside
this explicitly selected exact-once forest and its stopped high closure has
total cost `o(a)`.

### Proof of (3)

Write `R=R_s R_r`, according as the selected seed prime is simple or
repeated.  Split

\[
 D_F=D_{\rm low}D_{\rm high}
\]

at physical row value `X`.  Cancellation in the selected simple forest
gives

\[
 R_sA_F=2^{C_F}D_{\rm low}D_{\rm high},\qquad A_F\ge1.
                                                               \tag{5}
\]

Here equality in the abundance bound occurs only when `F` is empty.  The
exterior input to `H_X` contains `R_rD_high`.  Its only exterior odd
output `O_H` enters repeated rows of value at most `X`.  The physical-cut
identity and positive abundance give

\[
 \log _2(R_rD_{\rm high})<C_H+\log _2O_H.              \tag{6}
\]

The forest and closure are disjoint.  A simple forest row already receives
its unique incoming copy, so it cannot be reached again from `H_X`.
Moreover `D_low O_H` uses shared physical columns and hence divides the
product of all low repeated rows.  Thus

\[
 \log _2D_{\rm low}+\log _2O_H\le B_X.                 \tag{7}
\]

If `H_X` is nonempty, its abundance makes (6) strict.  If it is empty,
then `R_rD_high=1`, while `R>1` makes `F` nonempty and (5) is strict through
`A_F>1`.  Adding (5)--(7) proves (3).  This handles arbitrary branching, merging,
return paths, repeated prime powers, and sharing of low receiver columns.

## What this rules out, and what survives

The argument rules out an escape in which the exact-once mass is dispersed
through untracked multiplier collisions or is repaid repeatedly without
spending almost all of the dyadic budget.  The spending is now localised to
one concrete system built from the collision-free seed mass.

It does not bound `a`.  The full-successor low-multiplicity theorem can be
satisfied entirely inside `F union H_X`.  A high repeated row may send its
certified low-valuation factor to another row in the same fixed point, and
the complement needs only sublinear cost.  Therefore the missing input is
now a theorem forcing a positive fraction of the full-successor witnesses
or repeated repayment mass to leave this saturated system, or a theorem
showing that an `a-o(a)`-cost fixed point cannot have the required
abundance and exact cyclotomic orders.

The abc dependence is essential only for (1).  The cut (3), the low-column
capacity bound, and the finite audit are unconditional.

## Reproduction

From the repository root run

```bash
python3 -m py_compile ten/mass-new/exact_once_high_closure.py
python3 -B ten/mass-new/exact_once_high_closure.py \
  > ten/mass-new/exact_once_high_closure.log
```

The audit reconstructs the complete successor graph of each of the five
known unitary perfect numbers.  It verifies the shared low-column capacity,
the disjointness of the selected simple forest and high closure, the total
odd-row cost `a+1`, and the exact integer form

\[
 2^{C_F+C_H}\prod_{q^{e_q}\le X}q^{e_q}>R.
\]

At the theorem's small control thresholds the low repeated set happens to
be empty in all five known examples.  The audit therefore includes two
additional threshold controls.  The `X=9` control exercises a low repeated
row.  The `X=625` control on the largest known example exercises genuine
sharing: the binary row and the selected simple forest both pay the repeated
5-column, with combined load three, and that load is checked against its one physical
exponent-four capacity.

This finite audit checks the cut mechanics.  It does not verify the
asymptotic abc consequence.

## Dominant-simple branch

The follow-up
[`dominant_simple_circulation.md`](dominant_simple_circulation.md) applies
the localisation to a simple closer with `t=a-o(a)` and polynomial odd
output.  It proves that the closer lies in the repeated high closure, forces
at least `(1/2-o(1))a` bits of internal repayment, and separates a low
abundance core from a large circulation donor when the complementary cost is
below the `a/log a` scale.  The repeated circulation is still a genuine
escape, so this does not complete the uniform bound.

## Universal-cut follow-up

The graph consequence of universal cut repayment is analysed in
[`cut_expansion_countermodel.md`](cut_expansion_countermodel.md).  Reversing
edges gives a large flow from the distinguished supplier to each other row
separately, but it does not give simultaneous flows or vertex expansion.  A
weighted unary supplier chain satisfies every cut.  Iterating the cut only
forces linear growth of `log n` along that chain, and the current exponential
support bound for `log n` reduces this to a logarithmic lower bound on the
complementary dyadic cost.  Thus an additional non-reuse or side-factor
theorem is needed.
