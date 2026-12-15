# Exact classification at binary-forest defect at most two

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be a unitary perfect number with `a >= 1`.  Let `F` be its canonical
simple binary forest, stopped at repeated odd bases, and put

\[
 V=|F|,
 \qquad
 \Delta=a+1-V.
\]

Then

\[
 \boxed{\Delta\le2\quad\Longleftrightarrow\quad
        N\in\{6,60,90\}.}                           \tag{1}
\]

More precisely, `6` and `60` have defect one, while `90` has defect two.
This is an exact classification only of the first two defect levels.  It
does not classify unitary perfect numbers with `Delta >= 3` and therefore
does not classify all unitary perfect numbers.

## The defect budget

Let `D` be the complete odd transfer from the binary group to repeated odd
bases.  Write

\[
 C=\sum_{p\in F}v_2(p+1),
 \qquad E=C-V,
 \qquad b=\lceil\log_2D\rceil,                     \tag{2}
\]

where `b=0` when `D=1`.  Exact cancellation of the binary seed and its
simple forest gives

\[
 a+1=C+b,
 \qquad
 \boxed{\Delta=E+b}.                               \tag{3}
\]

If `D>1`, then `D` is odd and at least three, so `b>=2`.  Consequently the
only possibilities with `Delta <= 2` are

\[
 (D,E)=(1,1),\quad(1,2),\quad(3,0).                \tag{4}
\]

There is no defect-zero case.  Indeed, `Delta=0` would give `D=1` and
`E=0`.  A nonempty finite forest would then have an uncharged leaf of
dyadic cost one, hence a supposed odd prime `p` with `p+1=2`; while an
empty forest would put the nontrivial seed `2^a+1` into `D`, contradicting
`D=1`.

It is useful also to record the residual cut identity.  After cancellation
of the binary seed and all rows of `F`, the remaining odd prime-power rows
`x` satisfy

\[
 D\prod_{x\text{ residual}}(x+1)
   =2^b\prod_{x\text{ residual}}x.                 \tag{5}
\]

When `D=1`, equation (5) has no residual rows: otherwise the product of
the factors `(x+1)/x` would be strictly greater than one, whereas its
right-hand abundance is `2^b/D=1`.  Thus the two `D=1` cases below already
describe every odd row of `N`.

## Defect one: exactly `6` and `60`

Here `D=1` and `E=1`.  Every leaf is therefore an uncharged Mersenne-prime
row.  The forest is nonempty because the seed `2^a+1>1` has no repeated
boundary factor when `D=1`.  Each leaf spends at least one excess-cost
unit, so there is exactly one leaf, it is

\[
 3+1=2^2,
\]

and the forest is one path.  Every possible ancestor has cost one and is
obtained from its child `q` as `2q-1`.  Starting at the leaf gives

\[
 3\longleftarrow5\longleftarrow9,
\]

where `9` is composite.  Hence the only forests are

\[
 F=\{3\},\qquad F=\{5,3\}.                         \tag{6}
\]

Since `Delta=1`, one has `a=V`.  The root factorisations are respectively
`2^1+1=3` and `2^2+1=5`, so both forests close.  There are no residual
rows, and they give

\[
 N=2\cdot3=6,
 \qquad
 N=2^2\cdot5\cdot3=60.                             \tag{7}
\]

## The transfer-free defect-two case is empty

Now take `D=1` and `E=2`.  Again every leaf is a Mersenne prime.  Two
distinct leaves would cost at least the excesses of `3` and `7`, namely
`1+2=3`.  The forest is nonempty for the same seed-factorisation reason
as above; hence there is exactly one leaf and the forest is a path.

There are two exhaustive leaf types.

1. If the leaf is `7`, it spends both excess units because `7+1=2^3`.
   Every ancestor has cost one, and

   \[
   7\longleftarrow13\longleftarrow25.
   \]

   Thus the candidates `(V,a,root)` are `(1,2,7)` and `(2,3,13)`.

2. If the leaf is `3`, precisely one further row has cost two and all
   other rows have cost one.  A cost-two ancestor of a child `q` is
   `4q-1`.  Before that row the only possible cost-one prefix is empty or
   the single row `5`, because the next value would be `9`.  The two
   resulting chains are

   \[
   3\longleftarrow11\longleftarrow21
   \]

   and

   \[
   3\longleftarrow5\longleftarrow19
    \longleftarrow37\longleftarrow73\longleftarrow145.
   \]

   The possible `(V,a,root)` triples are therefore
   `(2,3,11)`, `(3,4,19)`, `(4,5,37)`, and `(5,6,73)`.

In every triple `a=V+1`, as required by `Delta=2`, but the root is not
`2^a+1`:

\[
 (2^a+1)_{a=2,3,3,4,5,6}=(5,9,9,17,33,65),        \tag{8}
\]

where the repeated entry `a=3` corresponds to the roots `13` and `11`.
Thus none of these six exhaustive forests is seed-compatible.  There is
no unitary perfect number in the case `(D,E)=(1,2)`.

## Transfer three: exactly `90`

It remains to take `D=3` and `E=0`.  Every forest row has dyadic cost one.

If `F` is empty, the seed factorisation gives `2^a+1=D=3`, so `a=1`.
If `F` is nonempty, every leaf must be charged, because an uncharged
cost-one leaf would equal one.  The single valuation unit in `D=3` permits
only one leaf, so the forest is a path.  Its leaf satisfies

\[
 p+1=2\cdot3,
\]

and hence is `p=5`.  A cost-one ancestor would be `2\cdot5-1=9`, which is
composite.  Therefore `F={5}`, and `Delta=2` gives `a=2`.  The two possible
binary skeletons are consequently

\[
 (a,F)=(1,\varnothing),\qquad(2,\{5\}).             \tag{9}
\]

In either skeleton the boundary payment makes `3` a repeated base.  Put
`X=3^e`, where `e>=2`.  The residual dyadic cost is `b=2`.  For odd `e`,
LTE gives `v_2(3^e+1)=2`, so no other residual row is possible.  Equation
(5) would then give

\[
 3(X+1)=4X,
\]

and hence `X=3`, contrary to `e>=2`.

For even `e`, one has `v_2(3^e+1)=1`.  With no further row the same
equation again forces `X=3`, so there must be exactly one further residual
prime-power row `Y`; its dyadic cost is one.  Equation (5) is now

\[
 3(X+1)(Y+1)=4XY,
\]

or equivalently

\[
 \boxed{(X-3)(Y-3)=12}.                            \tag{10}
\]

Since `X=3^e>=9`, the positive divisor equation (10) has the unique
prime-power solution

\[
 X=9,qquad Y=5.                                   \tag{11}
\]

For the empty-forest skeleton this gives

\[
 N=2\cdot3^2\cdot5=90.                             \tag{12}
\]

For the other skeleton, `5` is already the simple row in `F`.  It cannot
also be a second residual row with the same prime base.  Equivalently,
making that `5` repeated would remove it from `F` and add a factor of `5`
to the transfer, contradicting `D=3`.  Thus the skeleton `(a,F)=(2,{5})`
does not extend to a unitary perfect number.

## Verification and scope

The three surviving integers satisfy the unitary-perfect identity
directly:

\[
 (2+1)(3+1)=2\cdot6,
\]

\[
 (2^2+1)(3+1)(5+1)=2\cdot60,
\]

and

\[
 (2+1)(3^2+1)(5+1)=2\cdot90.
\]

Their forests and defects are replayed in
[`erdos1052-transfer-decomposition-replay.py`](erdos1052-transfer-decomposition-replay.py),
using the complete successor ledgers in
[`erdos1052-exact-ledger-check.py`](erdos1052-exact-ledger-check.py).  They
are the first three of the five known unitary perfect numbers; the other
two known examples have defects three and twelve.  Those finite checks
confirm the examples, while the case analysis above proves the
classification (1).

The result closes only the regime `Delta <= 2`.  It supplies no bound on
`Delta` for a general unitary perfect number and therefore does not prove
the uniform binary-exponent target.
