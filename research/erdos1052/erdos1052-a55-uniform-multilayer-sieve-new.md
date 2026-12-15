# A uniform multilayer sieve for the saved a=55 parent

Every accepted cost-one optional prime power in the saved closest continuation
has a support-saturated child.  Applying Bang--Zsigmondy to every divisor layer
of the child's least future row, rather than only to its top exponent, reduces
the entire unconsumed `smooth1` parent suffix to at most **122,287** candidate
prime bases, with at most one parent-interval exponent for each base.  The
exponent-one prime-row subcase has the sharper bound **382**.  This does not
enumerate the suffix's tens of millions of smooth vectors.

The reduction also excludes all 14 eligible prime rows currently recorded in
the pinned classification cache.  The cache is not complete, so this is not
yet a closure of the parent continuation or of `a=55`.

## Every accepted prime-power child is saturated

Write the saved parent's reduced residual as `A/D`.  Its budget is 19 and
`D` has the fixed 18-prime support

\[
 S=\{3,11,29,59,227,331,683,2971,4999,5393,25391,49391,
 41275621,48912491,7241830529,56089752671707511,
 43566774524335144948371487,
 39170694337062518001758950746875173\}.
\]

Every `smooth1` row has the form `y=2P-1`.  If accepted, `y=b^f` for one new
odd prime base `b`; exponent one is allowed but not assumed.  The allowed
factors of `P` are
either in `S` or are already-used bases which divide `A`; the latter have cap
one, equal to their valuation in `A`.  The acceptance gcd excludes every
already-used base not dividing `A`, and the cursor gcd makes `y` coprime to
`D`.  Consequently dividing the residual by `(y+1)/y` leaves denominator
support exactly `S`.  The row costs one unit, so its child has budget 18 and
support size 18.  Every completion therefore uses exactly the bases in `S`,
and every remaining row costs one.

## A uniform bound for the first future row

Assume such a child completes and let `x` be its least future physical row.
There are exactly 18 future rows and all are at least `x`, so for the child
residual `R`:

\[
 R\leq (1+1/x)^{18}\leq 1+{2^{18}-1\over x}.
\]

The child residual is

\[
 R={Ay\over D(y+1)}.
\]

The positive numerator of `R-1` before reduction is an integer, hence

\[
 {1\over R-1}\leq D(y+1)\leq D(y_{\max}+1).
\]

Thus

\[
 x\leq B=(2^{18}-1)D(y_{\max}+1),
\]

an explicit 898-bit integer.  Also `x>y>=y_min`.  Since the base of `x` lies
in `S`, the replay exhausts the finite superset

\[
 x=s^e,\quad s\in S,\quad y_{\min}<s^e\leq B,
 \quad v_2(s^e+1)=1.
\]

There are exactly 634 such pairs `(s,e)`.  This enumeration is of possible
first required rows, not of optional smooth products or prime-power rows `y`.

## Divisor-layer obstruction

For a candidate exponent `e`, put

\[
 \mathcal D(e)=\{d\mid e:e/d\text{ is odd},\ d\geq2\}.
\]

For every `d` in this set, `s^d+1` divides `s^e+1`.  Bang--Zsigmondy applied
to `s^(2d)-1` supplies an odd prime `r_d` with exact order `2d` modulo `s`.
There is no exception because `s` is odd and `2d>=4`.  Different layers have
different exact orders and therefore different primitive primes.

Let `F` be the union of the old prefix bases and `S`.  At the saturated child,
an odd successor prime outside `F` can only be the new prefix base `b`.
For each layer the replay tests every member of `F` for exact order `2d`.
Call a layer missing if no fixed recipient passes.  Since one prime `b` cannot
serve two different exact orders, any row with at least two missing layers is
impossible.  This immediately removes 432 of the 634 possible rows.

Of the remaining 202 rows:

- 191 have exactly one missing layer, and it is the top layer `d=e`;
- five have one missing lower layer; and
- six have no missing primitive layer.

For each of the last six, the replay divides the complete odd successor
`(s^e+1)/2` by every fixed prime in `F` to full valuation.  The remaining
cofactor would have to be a power of `b` no larger than the accepted parent row
`b^f=y`: no new base slot exists and the child numerator contains only
`b^f` outside `F`.  All six cofactors exceed `y_max`, so these rows are
impossible too.

Therefore the new base `b` of every completing prime-power row must divide one
of the 196 fixed integers

\[
 s^d+1,\qquad d\text{ the unique missing layer},
\]

coming from the one-missing-layer list.  The elementary bound
`omega(n) <= floor(log_2 n)` gives at most **122,287** prime bases in their
union.  The replay also verifies `y_max < 3*y_min`.  Since every odd prime base
is at least three, at most one exponent `f` can put `b^f` in the parent
interval.  Thus 122,287 also bounds the remaining prime-power rows.

For the exponent-one subcase `b=y`, the five lower-layer successors are below
`y_min`.  The remaining 191 fixed top-layer successors satisfy

\[
 y_{\min}^3>B+1.
\]

Each has at most two distinct prime divisors in the parent
interval.  Hence there are at most

\[
 2\cdot191=382
\]

possible completing prime rows `y`, before also imposing `y+1` smoothness and the
normal acceptance conditions.

## What remains

This changes the recommended next step.  A whole-tail smooth-vector stream is
no longer necessary for this parent.  Instead, certify the prime divisors of
the 196 fixed missing-layer successors.  For each resulting base, test the
unique possible exponent (if any) whose power lies in the parent interval,
retain only powers whose successor has the allowed smooth factorisation, and
run the normal child acceptance path on that bounded list.  Complete
factorisation of every successor is not logically required: targeted factor
certificates or certified cofactor bounds suffice.

The pinned cache contains 14 exponent-one prime rows satisfying the exact
parent interval, smoothness and gcd filters.  The replay proof-certifies those primes and checks
that none supplies the missing layer of any of the 196 successors, so all 14
are excluded by the uniform theorem.  The cache contains no labelled
nontrivial prime power, but that is useful evidence, not cache completeness.

## Replay and scope

[`erdos1052-a55-uniform-multilayer-sieve-replay.py`](erdos1052-a55-uniform-multilayer-sieve-replay.py)
hash-pins and reconstructs the saved 21,273-operation head, proof-certifies all
fixed and cached primes with bounded PARI/GP, derives the row bound, exhausts
the 634 finite row pairs, checks exact orders by modular arithmetic, verifies
the 432/191/5/6 partition and the 122,287/382 bounds, and snapshots the full
branch bundle before and after the read-only run.

No saved cursor, production log, classification cache or branch descriptor is
modified.  The result closes neither the other 189 logical saved items nor the
general uniform binary-exponent target.
