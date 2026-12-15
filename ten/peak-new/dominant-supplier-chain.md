# Supplier ancestry of a dominant simple closer

Status: exact paper deductions plus a local obstruction family.  The
dominant closer is eventually nonbinary when `D` is polynomial, but neither
simple ancestry nor cyclotomic splitting currently forces a contradiction.

## The closer is not a binary seed factor

For a simple closing row write

\[
             p+1=2^tD,\qquad D\le M.
\]

Suppose `p | 2^a+1`.  Since `2^tD=1 mod p`, multiplication of the seed
congruence by `D` gives

\[
 0\equiv D(2^a+1)\equiv2^{a-t}+D\pmod p.            \tag{1}
\]

Consequently

\[
             p\le2^{a-t}+D.                          \tag{2}

\]

In the dominant regime `t=a-o(a)` with polynomial `D`, the right side is
`2^o(a)`, while `p=2^{a-o(a)}`.  Thus (2) is impossible for all sufficiently
large `a`.  The simple column at `p` must be supplied by an odd row.

This elementary congruence also gives a finite criterion without asymptotic
notation: `2^(a-t)+D<p` excludes direct binary supply.

## Following simple suppliers backwards

If the supplier of a simple prime `p_i` is another simple row `p_(i+1)`,
then

\[
             p_{i+1}+1=c_i p_i,\qquad c_i\ge2
\]

because the quotient is even.  Hence

\[
 p_j-1\ge2^j(p_0-1).                                 \tag{3}

\]

The simple ancestry is strictly increasing and cannot cycle.  In the
dominant regime it reaches a repeated supplier before a binary seed root.
This is the terminal alternative proved in the
[dominant-path bound](../../research/erdos1052/erdos1052-h2-dominant-path-2026-12-13.md):
a simple row of cost at least `(a+3)/2` cannot have an all-simple ancestry
ending at a seed.  Since `t=a-o(a)`, the hypothesis holds eventually.

If the chain ends at a repeated row `q^e`, then `q^e+1` is divisible by the
top simple prime and

\[
             q^e\ge2^j(p_0-1).                       \tag{4}

\]

Write `e=2^v m` with `m` odd.  A general top simple prime can be `1 mod 4`,
so `e` need not be odd.  If its order for `q` is `2h`, then `h|e`, `e/h`
is odd, and `v_2(h)=v`.  In particular the top prime is
`1 mod 2^(v+1)`.

For every divisor `c>1` of `m`, put `d=2^v c`.  Then `q^d+1` divides
`q^e+1`, and Zsigmondy's theorem supplies a distinct receiver prime of order
`2d=2^(v+1)c`.  Since all output is internal after the closer is added,

\[
             \tau(m)-1\le k.                         \tag{5}

\]

where `k` is the number of preceding rows.  Thus a small supplier base
forces a large exponent whose odd part has few divisors.  An exponent with
prime odd part survives.

The physical size lower bound also grows with ancestry length.  If the
chain has `j` simple edges before the repeated row, then the odd part of the
unitary perfect number contains every chain row and the repeated supplier,
so (3)--(4) give

\[
 \log_2 n
 \ge a+(j+2)\log_2(p_0-1)+\frac{j(j+1)}2-O(j).       \tag{6}

\]

For `p_0=2^{a-o(a)}`, this is roughly `(j+3)a`.  There is currently no
upper bound for `log n` strong enough to contradict (6) at unrestricted
support.

## Arbitrarily long cost-one ancestry is locally possible

The simple chain cannot be bounded using only primality, exact-once supply
and dyadic cost.  Start from any odd prime `p_0>3`.  Given `p_i`, choose a
residue `r` modulo `12p_i^2` satisfying

\[
 r=1\pmod {12},\qquad
 r=-1\pmod {p_i},\qquad
 r\ne-1\pmod {p_i^2}.                                \tag{7}

\]

The conditions are compatible by CRT and `gcd(r,12p_i^2)=1`.  Dirichlet's
theorem gives infinitely many primes `p_(i+1)` in this class.  They satisfy

\[
 v_2(p_{i+1}+1)=1,\qquad
 v_{p_i}(p_{i+1}+1)=1.                                \tag{8}

\]

Iteration constructs a simple supplier chain of any prescribed finite
length, every new row having dyadic cost one and supplying exactly one copy
of its child.

The top prime is `1 mod 6`, so this chain can also end at a cost-one repeated
cube.  Choose an element of order six modulo the top prime, lift it modulo
the square while avoiding the unique lift whose cube is `-1`, impose
`q=1 mod 4`, and apply CRT and Dirichlet again.  Infinitely many prime bases
`q` then satisfy

\[
             v_2(q^3+1)=1,\qquad
             v_{p_j}(q^3+1)=1.                       \tag{9}

\]

Thus `q^3` supplies the top simple row exactly once.  Its cyclotomic split

\[
             q^3+1=(q+1)(q^2-q+1)                    \tag{10}

\]

has only the baseline and order-six layers.  Cyclotomic divisor counting
therefore creates no growing number of compulsory receivers in this
minimal-exponent branch.

The construction is local.  It does not close the other prime factors in
(8)--(10), balance abundance, or produce unitary perfect numbers.  It does
prove that a uniform ancestry-length bound, a forced high dyadic cost, or a
receiver-count contradiction cannot follow from these local conditions.

## Remaining global routes

The dominant simple branch now requires genuinely global input.  Viable
targets are:

1. show that the side factors created along a long cost-one ancestry cannot
   all be absorbed by the available repeated columns;
2. show that the two factors in (11), together with the other row
   successors, force too many distinct simple receivers;
3. combine the size lower bound (6) with a substantially stronger support
   or radical upper bound for complete unitary perfect numbers.

The two-radical theorem controls the geometric growth of all sorted rows,
but its current full-product bound still permits (7) when the total support
grows.
