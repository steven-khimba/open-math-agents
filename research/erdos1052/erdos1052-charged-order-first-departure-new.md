# Odd order blocks must be spent at the first departure

Fix a unitary perfect number and its binary simple forest. Let \(z\) be
a simple seed root, and put

\[
        t_z=\frac{\operatorname{ord}_z(2)}2.
\]

Thus \(t_z\mid a\), where \(a\) is the binary exponent, and
\(2t_z\mid z-1\). The elementary congruence supplied by an odd divisor
of \(t_z\) persists down every uncharged cost-one unary stem. At the
first departure from such a stem it gives a quantitative alternative
between dyadic cost and a product of incomparable children.

## The first-departure lemma

Let \(L>1\) be any odd divisor of \(t_z\). Starting at \(z=p_0\), follow
the forced child for as long as the current row is uncharged, unary and
of dyadic cost one. Thus, before the first departure,

\[
             p_i+1=2p_{i+1}.                         \tag{1}
\]

If the stem reaches a terminal, regard that terminal as the departure
row. At the departure row \(p\), write its complete successor as

\[
             p+1=2^c M Q,                            \tag{2}
\]

where \(c\ge1\), \(M\) is the repeated-prime output, and \(Q\) is the
product of all immediate simple children. In particular \(Q=1\) at a
terminal. Then

\[
 p_i\equiv1\pmod {2L}\quad\text{on the whole stem},  \tag{3}
\]

and

\[
 \boxed{\quad
  2^{c-1}MQ\equiv1\pmod L,
  \qquad 2^{c-1}MQ\ge L+1.
 \quad}                                               \tag{4}
\]

Indeed \(z\equiv1\pmod {2L}\). If \(p_i\equiv1\pmod L\), equation
(1) and invertibility of two modulo \(L\) give
\(p_{i+1}\equiv1\pmod L\). Since \(p_{i+1}\) and \(L\) are odd, this
improves to \(p_{i+1}\equiv1\pmod {2L}\), proving (3) by induction.
Dividing (2) and the congruence \(p\equiv1\pmod {2L}\) by two gives
the first assertion in (4). The integer on the left is
\((p+1)/2>1\), so an integer congruent to one modulo \(L\) is at least
\(L+1\).

Two immediate consequences are worth keeping explicit. Every vertex
on the stem is at least \(2L+1\), so a stem with \(L\to\infty\) cannot
enter a fixed limiting pure path before a departure. Also, because
\(M\mid D\) for the fixed binary transfer \(D\), a departure of cost at
most \(K\) satisfies

\[
             Q\ge \frac{L+1}{2^{K-1}D}.              \tag{5}
\]

Thus a bounded-cost first departure has a growing simple-child product.
This remains true when the departure is a fork of unbounded width.

## Aggregating disjoint charged roots

Take a nonempty collection of distinct simple seed roots \(z\), and
choose odd divisors \(L_z>1\) of their half-orders. Let
\(c_z,M_z,Q_z\) be the data at
their first departure rows, and put

\[
 E=\sum_z(c_z-1),\qquad Q=\prod_zQ_z.
\]

The seed-root trees are disjoint by unique simple supply. Hence the
departure rows are distinct, their repeated outputs use disjoint
valuation units, and

\[
              \prod_z M_z\mid D.                    \tag{6}
\]

Their simple children are also mutually incomparable: children at one
departure lie in that seed-root tree, and distinct seed-root trees do
not meet. Multiplying (4) therefore gives the aggregate inequality

\[
 \boxed{\quad
       2^E DQ\ \ge\ \prod_z(L_z+1)
       \ >\ \prod_zL_z.
 \quad}                                               \tag{7}
\]

For example, with \(R=\prod_z(L_z+1)/D>1\), either

\[
       E\ge\tfrac12\log_2R
       \quad\text{or}\quad
       Q>\sqrt R.                                     \tag{8}
\]

In the second alternative the children counted by \(Q\) form a genuine
antichain. The same terminal-witness count used in
[the charged-root large-child theorem](erdos1052-charged-root-large-child-new.md)
then turns sufficiently large \(Q\) into an individual child \(r\)
with

\[
       \log_2 r\gg_D
       \sqrt{\log Q\,\log\log(Q+3)}.                 \tag{9}
\]

For completeness, put \(X=2^U\). If every child in this antichain is
at most \(X\), assigning distinct terminal descendants bounds its
cardinality by \(M(X)+J\), where \(M(X)\) counts Mersenne primes up to
\(X\) and \(J=\Omega(D)\) counts charged terminal units. Hence

\[
 Q\le 2^{U(M(2^U)+J)}
   \le 2^{C U^2/\log(U+2)+JU}
\]

for an absolute \(C\). Taking
\(U=c\sqrt{\log_2Q\,\log\log(Q+3)}\) with sufficiently small absolute
\(c>0\) contradicts this inequality for large \(Q\), which proves
(9). This is the general antichain adaptation also recorded in
[the charged-child terminal frontier](erdos1052-charged-child-terminal-frontier-new.md).

The full-block allocation in
[the primitive charged-root frontier](erdos1052-primitive-charged-root-frontier-new.md)
may be used here: retain the odd part of each block assigned to a
charged root, omit the roots for which that odd part is one, and take
the remaining values for \(L_z\). When the assigned odd uncovered
part is greater than one, this gives a nonempty collection and
\(\prod_zL_z\) is exactly that odd uncovered part. No
coprimality between the \(L_z\)'s is needed for (7); the physical
disjointness is in the departure rows and their output ledgers.

## Exact scope and the remaining two-tail escape

This is an intermediate-row version of the order congruences in
[the primitive-relay note](erdos1052-primitive-relays.md), not a
replacement for their terminal receiver bounds. Its new useful point
is the first-departure localisation and the product inequality (7).
It applies at every fixed transfer and does not assume bounded width,
depth, or terminal count.

It does **not** close fixed transfer:

1. If the moving uncovered part of \(a\) is a power of two, there is no
   growing odd \(L_z\) to insert in the lemma.
2. Even for \(L_z\to\infty\), one row of cost \(O(\log L_z)\) can pay
   the first alternative in (8). The global dyadic budget is of order
   \(a\), whereas the required payment here is only logarithmic in an
   odd divisor of \(a\).
3. A large antichain product in the second alternative can feed two
   long pure tails. The antichain estimate forces a large child but
   does not bound the number of seed starts or make the product of two
   limiting path abundances irrational.

In particular, the residue persistence proves that a charged root with
a growing odd half-order cannot attach to a fixed limiting tail through
an entirely cost-one unary stem. It must first charge, fork, use a
higher dyadic cost, or terminate. A single such departure is fully
compatible with the two-infinite-pure-path alternative in the
fixed-transfer dichotomy. Ruling that alternative out still requires
arithmetic information about the two normalised path limits, beyond
terminal counting, antichain size, and the recurrence alone.
