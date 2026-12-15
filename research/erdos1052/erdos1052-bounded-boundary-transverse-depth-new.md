# Bounded boundary forces transverse simple depth

The boundary--depth estimate in
`erdos1052-wiki-boundary-depth-synthesis-new.md` says that an unbounded
binary exponent with bounded boundary must have unbounded simple depth.  This
note applies an existing bounded-off-path finiteness theorem to rule out the
one-spine version of that escape. With bounded boundary,
arbitrarily large binary exponent forces unbounded simple support away from
*every* single ancestry path.  Quantitatively, the forest contains either two
deep disjoint components or a fork with two deep arms.

This is a global statement about complete unitary perfect numbers.  It does
not rule out the resulting two-tail configuration.

## Definitions

Let `N` be unitary perfect.  Let `R` be its repeated odd prime bases and `P`
its simple odd prime bases.  Direct an edge `p -> q` in `P` when `q | p+1`.
As usual, a simple column has at most one parent and edges strictly decrease
the prime, so `P` is a finite rooted forest.  Let `T` be its terminal
vertices and put

\[
 K(N)=|R|+|T|.
\]

For a root-to-terminal ancestry path `Q`, write

\[
 j_Q(N)=|P\setminus Q|,
 \qquad j(N)=\min_Q j_Q(N),                           \tag{1}
\]

with `j(N)=0` when `P` is empty.  Thus `j(N)` is the least number of simple
vertices which must be discarded to put the entire simple support on one
path.  It measures transverse width rather than maximum depth.

## Existing finite one-spine theorem

For every pair of constants `B,J`, the set

\[
 \{N:N\text{ unitary perfect},\ K(N)\le B,\ j(N)\le J\}              \tag{2}
\]

is finite.

This is the bounded-repeat, bounded-off-path result already stated and proved
in `erdos1052-one-terminal-chain.md`; here is its mechanism in the
present notation.  If (2) were infinite, bounded-binary-exponent finiteness
would let us take a sequence with `a=v_2(N)->infinity`.  Diagonalise the
exponent of every fixed odd prime.  The bounds `|R|<=B` and `j(N)<=J` imply at
most `J+1` simple terminals.  Assigning vertices to terminal descendants
gives a uniform reciprocal tail bound for the simple abundance, while the
at most `B` moving repeated components also have a uniform tail.  Hence the
odd abundance passes to the diagonal limit and equals two.

The limiting simple support is infinite: otherwise the finite retained odd
prime powers would form an odd unitary perfect number, which is impossible.
After the finitely many limiting forks, the infinite part is a finite union
of disjoint unary prime tails.  A single surviving tail is impossible.  Its
finite products telescope, and rationality of its limiting abundance would
make its bounded integer error sequence eventually periodic; one affine
period would then make a later prime divisible by an earlier prime.  This is
the arbitrary-multiplier unary-chain irrationality argument recorded in the
same note.  Therefore at least two disjoint infinite tails survive.

Choose `J+1` fixed primes on each of two tails beyond their last common
vertex.  All are present in sufficiently late members of the diagonal
sequence, and comparability of two fixed vertices has stabilised.  No one
ancestry path can contain primes from both disjoint tails, so it omits at
least `J+1` of these fixed primes.  This contradicts `j(N)<=J` and proves
(2).

No repeated base or exponent is fixed in this argument; only their number is
bounded.  This distinction is why (2) applies to the bounded-`K` escape from
the new boundary theorem.

## Consequence for an unbounded binary exponent

Fix `B`.  Along any sequence of distinct unitary perfect numbers satisfying

\[
 K(N)\le B,
\]

one has

\[
 \boxed{j(N)\longrightarrow\infty.}                  \tag{3}
\]

Indeed, for each fixed `J`, (2) leaves only finitely many members with
`j(N)<=J`.  In particular, the bounded-boundary branch cannot consist of one
deep ancestry spine with only boundedly many exceptional simple vertices.
The case of one simple terminal is included: then the whole forest is one
path and `j(N)=0`, so only finitely many such numbers occur for fixed `B`.

There is a useful geometric form of (3).  Choose a longest root-to-terminal
path `Q`.  Every vertex outside `Q` lies on a terminal path different from
the terminal of `Q`.  Since `|T|<=B`, one of at most `B-1` other terminal
paths has an off-`Q` segment of length at least

\[
 \left\lceil {j(N)\over B-1}\right\rceil.             \tag{4}
\]

If that path is in another component, it and `Q` are two disjoint paths of
at least this length.  If it is in the same component, it diverges from `Q`
at a fork.  Because `Q` is longest, the remaining arm of `Q` is at least as
long as the off-`Q` arm.  Thus (3) implies:

\[
 \boxed{\text{bounded }K\text{ and unbounded }a
 \Longrightarrow\text{ two disjoint simple arms have unbounded length}.} \tag{5}
\]

For `B<=1`, (2) already leaves only finitely many candidates, so the
denominator in (4) is not needed.

## Interaction with the boundary--depth estimate

The LTS-Wiki inputs give

\[
 a\le \left(2^{1+K\max(1,d)}\right)^{2^{1+K\max(1,d)}},              \tag{6}
\]

where `d` is maximum simple depth.  Previously, the bounded-`K` escape from
(6) required only `d->infinity`.  Equations (3)--(5) sharpen it: one long
chain is insufficient.  The forest must develop transverse depth, in the
form of two long disjoint components or a genuine fork with two long arms.

The exact depth-12 local component in
`erdos1052-bounded-local-boundary-deep-chain-new.md` tests only a single
spine and therefore does not model this surviving global escape.  Likewise,
any argument which controls one distinguished seed arm but leaves a bounded
number of vertices off that arm now gives finiteness when `K` is bounded.

## Remaining obstruction

The proof deliberately stops at two tails.  Each individual infinite unary
tail has irrational limiting abundance, but the product of two such limits
is not known to be irrational.  In a finite unitary-perfect ledger, the two
tails can also exchange repeated transfer through the bounded repeated
boundary.  Ruling out (5) therefore needs a genuinely simultaneous theorem:
for example, a two-tail abundance-independence result, or an exact transfer
constraint coupling both arms to the same repeated and binary boundary.

This eliminates the single-spine subbranch of bounded-boundary escape, not
the full bounded-boundary branch and not the unbounded-boundary branch.
