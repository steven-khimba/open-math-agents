# A dominant simple closer forces linear circulation

The [elementary repayment proof](../growth/repayment.md) supersedes (6)–(8), including indirect supply.

## Setup

Assume the dominant-simple alternative isolated in
[`ten/peak-new/dominant-supplier-chain.md`](../peak-new/dominant-supplier-chain.md).
Thus a simple odd row `p` satisfies

\[
 p+1=2^tD,\qquad t=a-o(a),\qquad \log _2D=O(\log a),              \tag{1}
\]

Its increasing simple-supplier ancestry ends at a repeated row `q^e`, with
`e>=2`.  Write the intervening simple chain as
`p=p_0,p_1,...,p_j`.  The general exponent `e` need not be odd.
Put

\[
 c=a+1-t=o(a).                                                   \tag{2}
\]

This is the total dyadic cost of every odd row other than `p`.

The deductions below use the full abc exact-once mass input from
`README.md`.  They do not exclude the dominant closer.  They reduce it to a
large internal circulation regime and quantify the sizes that any surviving
configuration must contain.

## The closer lies in the repeated high closure

The exact-once forest and its stopped repeated closure have total dyadic cost
`a-o(a)`.  Since `p` alone has cost `a-o(a)`, it belongs to that selected
system for all sufficiently large members of the sequence.

It cannot belong to the selected simple binary forest.  It is not a seed
root, by the elementary dominant-closer congruence in the cited
supplier-chain note.
If it were strictly below a simple seed root, the binary-path cost cap would
give

\[
 2t+C+\log _2D<a+3,                                               \tag{3}
\]

where `C>=1` is its ancestral cost.  Equations (1)--(2) make the left side
`2a-o(a)`, a contradiction.  Therefore

\[
 \boxed{p\text{ lies in the stopped high repeated closure.}}       \tag{4}
\]

This eliminates the possibility that the abc exact-once mass reaches the
dominant closer through an ordinary binary-simple path.

## At least half of a bit-linear repayment

Let

\[
 S=2^a+1,\qquad b=v_q(S),\qquad d=v_q(D).
\]

The repeated source row gives `p_j | q^e+1`.  The increasing ancestry gives
`p_j>=p`, and hence

\[
 e\log _2q\ge\log _2(p-1)=a-o(a).                    \tag{5}
\]

Exact conservation in the `q`-column says that the odd rows supply `e-b`
copies after the binary contribution is removed.  The bottom closer `p`
supplies at most `d` of them.

If `q` is an exact-once seed prime away from `a`, then `b=1`.  Since `e>=2`
and `d log_2 q<=log_2D=O(log a)`, equations (1) and (5) give

\[
 (e-b-d)\log _2q\ge\frac12a-o(a).                    \tag{6}
\]

Otherwise the whole binary contribution at `q` is contained in the
discarded seed factor `S/U`.  The abc exact-once estimate gives

\[
 b\log _2q\le\log _2(S/U)=o(a),
\]

and therefore the stronger lower bound `a-o(a)` holds in place of the
right side of (6).  Uniformly in both cases,

\[
 \boxed{
 \sum_{x\ne p,2}v_q(x+1)\log _2q
 \ge\frac12a-o(a).
 }                                                       \tag{7}
\]

Here `x` ranges over the other physical odd prime-power rows.  Thus the
dominant simple closer forces linear actual repayment inside its complement.
The polynomial output `D` of `p` has already been removed and cannot pay this
mass.

There are at most `c` other odd rows.  Consequently one physical row `x`
satisfies

\[
 v_q(x+1)\log _2q
 \ge\frac{(1/2-o(1))a}{c},
\]

and hence

\[
 \boxed{\log _2x\ge\frac{(1/2-o(1))a}{c}.}             \tag{8}
\]

This row is distinct from `p` and from the repeated base `q` itself, since
`q` does not divide `q^e+1`.

## The complement needs logarithmically many rows

Let `m` be the number of odd rows other than `p`, and let `A_rest` be their
abundance.  Removing the row `p` from the exact global abundance identity
gives

\[
 A_{\rm rest}
 =\frac{2^{a+1}p}{(2^a+1)(p+1)}.                       \tag{9}
\]

In particular

\[
 2-A_{\rm rest}
 =\frac{2(2^a+p+1)}{(2^a+1)(p+1)}
 =2^{-a+o(a)}.                                         \tag{10}
\]

The finite-product gap for `m` integer prime-power rows gives

\[
 2-A_{\rm rest}\ge\frac1{2(8m)^{2^m}}.
\]

Combining this with (10) yields

\[
 \boxed{
 m\ge\log _2a-O(\log\log\log a),
 \qquad
 c\ge m.
 }                                                       \tag{11}
\]

This strengthens the general abundance-core count from order `log log a` to
order `log a` in the dominant-simple regime.  The stronger [cut estimate](../growth/boundary.md) applies to the complement with just one outside odd prime.

## A global size separation when the remaining cost is small enough

Equation (8) gives one circulation donor of exponential size on the scale
`a/c`.  A corresponding low abundance core can be separated whenever

\[
 \frac ac\ge 12\log _2(c+2).               \tag{12}
\]

On indices satisfying (12), put

\[
 X=2^{a/(6c)}.
\]

Rows above `X` have total log abundance at most `c/X`.  Removing them from
(9), and applying the finite-product gap to the remaining rows, shows that
the number `m_X` of rows of value at most `X` satisfies

\[
 \boxed{
 m_X\ge\log _2(a/c)-O(\log\log(a/c)+1).
 }                                                       \tag{13}
\]

At the same time (8) supplies a distinct circulation donor above
`2^(a/(3c))`, for all sufficiently large members of the sequence.  Thus a
survivor has both a low abundance core and a much larger circulation row.

On the complementary indices the failure of (12) gives

\[
 c\log(c+2)=\Omega(a),                                  \tag{14}
\]

so the supposedly small complement still costs at least order
`a/log a`.  Both alternatives remain compatible with `c=o(a)`.

## Why this does not exclude the closer

The new information is linear circulation, not a contradiction.  A
sublinear-cost repeated strongly connected component can carry arbitrarily
large valuation weights in the abstract ledger.  The local construction in
`ten/peak-new/dominant-supplier-chain.md` also builds arbitrarily long
cost-one simple ancestry and ends it at a repeated cube.  Thus multiplicative
order and the low-multiplicity successor theorem do not remove the chain.

To finish this branch one needs an arithmetic theorem pricing the circulation
in (7), such as a bound on the number of large `q`-adic packets that can be
carried by `c` actual successors, or a uniform restriction on a repeated SCC
containing both the supplier `q^e` and the high donor forced by (8).  Aggregate
cut identities and abundance alone permit this circulation.

