# The lower-supplier envelope when exponents are at most three

This note audits the proposed envelope recurrence for a collection `J` of
odd full powers.  It isolates exactly what follows from the lower-supplier
ledger and records a small cyclotomic improvement.  The conclusion is
conditional on the ledger premise below; it does not prove that premise for
an arbitrary cut.

Write the full powers in increasing order as

\[
       X_i=q_i^{e_i},\qquad H_i=\log _2X_i.
\]

Assume that every repeated exponent is at most `E`, and that at a row of
height `T` the contribution coming from lower full powers has logarithmic
weight at least `T-B`.  A packet of `v` copies of the receiver base has
weight

\[
                 v\log _2q_i={v\over e_i}T.          \tag{1}
\]

It comes from a donor `X_j` for which `q_i^v | X_j+1`, and hence

\[
                 v\log _2q_i\le H_j+1.               \tag{2}
\]

The harmless `1` can be included in `B` below.

## The indivisible-packet qualification

The statement that lower rows contribute at least `T-B` is not by itself a
partition of all `e_i` copies.  Nevertheless, if `T>EB`, omission of even
one copy would omit at least

\[
                      \log _2q_i=T/e_i\ge T/E>B,
\]

which is impossible.  Thus above the bounded initial range `T<=EB`, all
copies are supplied from below and their multiplicities form an integer
partition of `e_i`.  This is the point at which the exponent cap is used.

## Exponents at most two

For `E=2` the possible packet partitions are

\[
             1,\qquad 2,\qquad 1+1.
\]

The first two use one donor.  In the last case there are two donors, each
of height at least `T/2-O(1)`.  Consequently

\[
 H_i\le\max\{H_{i-1}+C,\;2H_{i-2}+C\},               \tag{3}
\]

where `C=O(B+1)`.  Its homogeneous rate is `sqrt(2)`.  This part of the
proposed recurrence is correct.

## Exponents at most three

For a cubic receiver the new partitions are `3`, `2+1`, and `1+1+1`.
Together with the square receiver `1+1`, the complete safe recurrence is

\[
\begin{split}
H_i\le\max\{&H_{i-1}+C,\;2H_{i-2}+C,\;3H_{i-3}+C,\\
             &\min(\tfrac32(H_{i-1}+C),
                    3(H_{i-2}+C))\}.                 \tag{4}
\end{split}
\]

The simultaneous second bound in the last term comes from the one-copy
donor in a `2+1` split.  In particular the term `2H_{i-2}` must not be
dropped: it is the ordinary square receiver supplied once by each of two
distinct rows.  Discarding the simultaneous bounds from (4) gives the
coarser proposed rate `3/2`.

## A cubic row cannot be the double donor of the next cubic row

There is a useful exact obstruction to the `3/2` branch.  Suppose the
double donor in a `2+1` split for row `i` is the immediately preceding row
and that this preceding row is also cubic.  Since the two cubic full powers
are ordered, write them as `r^3<q^3`, so `r<q`.  Double supply would give

\[
 q^2\mid r^3+1=(r+1)(r^2-r+1).                       \tag{5}
\]

The odd prime `q>r` cannot divide `r+1`, and
`q^2>r^2>r^2-r+1`.  Equation (5) is impossible.

Now consider a `2+1` row `i`.

* If its double donor occurs at or before `i-2`, then
  `H_i<=3(H_{i-2}+1)/2`, which is already covered by
  `2H_{i-2}+O(1)`.
* If its double donor is row `i-1`, that row is not cubic by (5), so its
  exponent is at most two.  Applying (3) to it and then multiplying by
  `3/2` gives

\[
 H_i\le\max\{\tfrac32H_{i-2},\;3H_{i-3}\}+O(C).
\]

Thus (4) sharpens to the uniform envelope

\[
 H_i\le\max\{H_{i-1}+C',\;2H_{i-2}+C',\;
                         3H_{i-3}+C'\}.               \tag{6}
\]

The homogeneous rate in (6) is

\[
             \rho=\max\{1,\sqrt2,\sqrt[3]3\}
                  =\sqrt[3]3<1.443.                  \tag{7}
\]

The additive constant only changes the leading factor: after adding a
sufficient fixed multiple of `C'` to the initial envelope, induction gives

\[
 H_i\ll (\max\{H_0,H_1,H_2\}+B+1)\rho^i.             \tag{8}
\]

## Why the packet argument alone stops at the cube root

The exponent `rho` in (7) is sharp for the abstract recurrence.  Ignoring
additive constants, repeat a three-row type pattern

\[
  (\hbox{exponent at most two}),
  (\hbox{exponent at most two}),
  (\hbox{cubic }2+1).
\]

The successive growth factors can be `4/3,3/2,3/2`; their product is
three.  Explicitly, the envelope values

\[
 H_{3m}=3^m,\quad
 H_{3m+1}=4\,3^{m-1},\quad
 H_{3m+2}=2\,3^m                                      \tag{9}
\]

saturate in turn the two-step square bound, the next two-step square
bound, and the cubic `2+1` bound.  Therefore an improvement below
`3^(1/3)` needs more than packet sizes and the elementary prohibition (5):
for example, arithmetic incompatibility among the two square rows and the
following cubic receiver, or a global output/capacity constraint.

## General finite partition check

For a packet partition `e=v_1+...+v_r`, in decreasing order, all the
simultaneous rank bounds give the one-row geometric rate

\[
       \lambda(e;v_1,\ldots,v_r)
       =\min_{1\le j\le r}(e/v_j)^{1/j}.              \tag{10}
\]

Maximising (10) over `e<=E` reproduces `sqrt(2)` for `E=2` and `3/2`
for the unrefined `E=3` ledger.  The accompanying audit enumerates these
partitions and checks (9).  Formula (10) is only the raw one-row envelope;
the cyclotomic adjacency argument is what improves `E=3` to (7).

