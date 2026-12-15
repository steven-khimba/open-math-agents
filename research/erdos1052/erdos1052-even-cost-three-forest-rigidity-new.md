# Rigidity of the three-unit even primitive forest

The deep-forest dichotomy gives a cost of at least three for an even
primitive recipient whose complete simple forest has no repeated endpoint
other than its source. The bound is attained by the audited local witness in
[`erdos1052-even-primitive-cost-three-witness-new.md`](erdos1052-even-primitive-cost-three-witness-new.md).
This note classifies equality and aggregates it across disjoint primitive
forests.

The conclusion is a cost--self-return tradeoff, not a uniform bound. A
three-unit forest is forced to return through two distinct simple children;
many such forests therefore consume quadratically many copies of the source
column.

## Equality has one shape

Let `p^e` be a repeated odd source row in a unitary perfect number, with `e`
even. Let `r` be a simple direct recipient of `p^e+1` such that

\[
 r\equiv1\pmod{4p}.                                   \tag{1}
\]

Every even primitive-layer recipient in the all-divisor construction has
(1). Suppose that the complete simple-descendant forest rooted at `r` sends
no occurrence to a repeated base different from `p`, and suppose its total
dyadic cost is exactly three. Then there are distinct positive integers
`u,v` and distinct simple primes `x,y` such that

\[
 \boxed{
 r+1=2xy,
 \qquad x+1=2p^u,
 \qquad y+1=2p^v.
 }                                                     \tag{2}
\]

In particular the forest is exactly a two-child fork, all three rows have
cost one, and it returns `u+v` copies to the source column.

To prove this, (1) gives `v_2(r+1)=1` and `p` does not divide `r+1`.
Every immediate odd successor is therefore a simple child: an immediate
repeated successor would be neither `p` nor permitted by the no-export
hypothesis. A simple child occurs to valuation exactly one in `r+1`, because
its physical column has exponent one.

The root already spends one of the three units. Every child costs at least
one, so there are at most two. If it has two children, they spend the
remaining two units, so both have cost one and there is no further simple
row. A cost-one odd row is nonterminal. Its odd successor factors
cannot be simple, cannot use a repeated base different from `p`, and hence
must all be `p`. This gives (2). The children are distinct, since two
occurrences of one child would overfill its simple column; consequently
`u` and `v` are distinct as well.

It remains to exclude one immediate child. In that case

\[
 r+1=2x,\qquad x\equiv1\pmod p.                      \tag{3}
\]

If `x` spends both remaining units, it has no simple descendant and
`x+1=4p^h` for some `h>=0`. For `h>=1` this makes `x=-1 mod p`, contradicting
(3); for `h=0` it gives `x=3`, and (3) would force the odd prime `p` to
divide two. If instead `x` costs one, the final unit permits exactly one
simple child `y`. Equation (3) and `x+1=2y` give `y=1 mod p`. The cost-one
row `y` is nonterminal, cannot return to `p`, cannot export to another
repeated base, and has no dyadic budget left for a simple child. This is
again impossible. A larger cost at `x` already exceeds three. Hence (2) is
the unique equality shape.

## Quadratic self-return from several equality forests

Now take `S` pairwise disjoint nonexporting forests of the above kind, all
rooted at distinct direct simple recipients of the same source group, and
assume all have cost exactly three. Their `2S` child primes are pairwise
distinct. Indeed, a shared child would have two incoming occurrences and
could not be simple.

The map

\[
 h\longmapsto 2p^h-1                              \tag{4}
\]

is injective. Thus the `2S` positive return exponents appearing in (2) are
pairwise distinct. Their sum is at least the sum of the first `2S` positive
integers. If `V_{p,p}` denotes the complete source-group self-return, then

\[
 \boxed{V_{p,p}\ge1+2+\cdots+2S=S(2S+1).}             \tag{5}
\]

Other rows returning to `p` only increase the left side.
Since the established exterior input is `H=e-V_{p,p}>0`, every such
collection also satisfies

\[
 e>V_{p,p}\ge S(2S+1).                                \tag{6}
\]

## When only some nonexporting forests attain equality

Apply this to the `K=k\tau(n)` all-divisor roots for an even source

\[
 e=2^t p^k n,\qquad t\ge1,\quad (p,n)=1,\quad n\text{ odd}.
\]

Use the classification from the deep all-divisor corollary: `R` roots are
repeated, `E` simple-root forests eventually export to a repeated base other
than `p`, `I` of those export immediately, and `P` simple-root forests have
no such export. Thus `R+E+P=K`. Let `S<=P` count the `P` forests of exact
cost three. Every other `P` forest has integral cost at least four.

The source costs one; the `R` and `I` roots cost at least one each; the
`E-I` forests cost at least two; the `S` equality forests cost three; and the
remaining `P-S` forests cost at least four. Since all odd-row dyadic costs
sum to `a+1`, where `a=v_2(N)`, this gives

\[
 \boxed{a\ge K+(E-I)+3P-S,}                            \tag{7}
\]

together with (5). In the all-simple, no-non-source-export branch,
`R=E=I=0` and `P=K`, so

\[
 \boxed{a\ge4K-S,\qquad V_{p,p}\ge S(2S+1).}          \tag{8}
\]

Equivalently, if `L=max(0,4K-a)`, then at least `L` forests must attain
equality and

\[
 \boxed{V_{p,p}\ge L(2L+1).}                          \tag{9}
\]

At the cheapest extreme `S=K`, equations (8) recover `a>=3K` and add the
new constraint

\[
 V_{p,p}\ge K(2K+1).                                  \tag{10}
\]

## Scope and relation to earlier work

The unit-cost branching expansion in
[`erdos1052-branching-strata.md`](erdos1052-branching-strata.md) treats much
larger pure return trees and their 2-adic phases. The result here isolates
the equality case of the newer complete-forest cost lemma. Its additional
content is the unique two-leaf shape and the aggregate distinct-exponent
bound (5).

This still does not prove a uniform exponent bound. The source exponent can
be far larger than the quadratic return in (5), as the explicit cost-three
witness illustrates. Equations (7)--(10) do, however, remove the possibility
that many cheapest forests recycle through the same few return exponents.
Any completion using the cheapest local escape must fund their quadratic
total in the one physical source column.
