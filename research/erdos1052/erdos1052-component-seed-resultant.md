# A seed-order resultant for an arbitrary branching component

This note records an exact relation between the dyadic exponent and one
complete simple component of the binary forest.  It allows arbitrary
branching and arbitrary placement of repeated output.  It is a structural
constraint, not a proof of fixed-transfer finiteness.

## Component compression

Let `z` be a simple seed root, so `z | 2^a+1`.  Take its complete simple
descendant component.  At a row `p`, write

\[
 p+1=2^{c_p}m_p\prod_{q\text{ simple child of }p}q,
\]

where `m_p` is supported on the repeated odd bases.  Put

\[
 C=\sum_p c_p,\qquad M=\prod_p m_p.
\]

Cancellation of every non-root simple prime gives

\[
 \prod_p\left(1+\frac1p\right)=\frac{2^CM}{z}>1.
\]

Thus the aggregate reverse defect

\[
                         V=2^CM-z
\]

is a positive integer.  For fixed binary transfer, `M` is a divisor of
that transfer, even though the shape and size of the component may vary.

## Exact seed-resultant lemma

Put

\[
 g=\gcd(a,C),\qquad A=a/g,\qquad B=C/g.
\]

Then

\[
 \boxed{\quad z\mid V^A-(-1)^B M^A.\quad}                 \tag{1}
\]

Indeed `2^C M = V (mod z)`.  Raising to the power `A`, and using
`CA=Ba` and `2^a=-1 (mod z)`, gives (1).

The integer on the right is nonzero except for the trivial component

\[
                         z=3,\quad C=2,\quad M=V=1,
\]

at an odd seed exponent.  To see this, equality to zero requires `B` even
and `V=M`.  It then gives `z=M(2^C-1)`.  A simple root is not one of the
repeated bases supporting `M`; primality therefore forces `M=1` and
`z=2^C-1`.  A Mersenne prime has prime exponent `C`.  Since
`B=C/g` is even, this leaves `C=2`, `g=1`, and `z=3`.

Away from that exception,

\[
 z\le V^A+M^A\le2\max(V,M)^A.                            \tag{2}
\]

Equivalently, if `max(V,M)>1`,

\[
 A\ge\frac{\log z-\log2}{\log\max(V,M)}.                 \tag{3}
\]

There is also an exact order version.  Since a simple root is coprime to
`M`, let `d=ord_z(2)/2`; then `d|a` and `a/d` is odd, and

\[
 \operatorname{ord}_z(VM^{-1})
   =\frac{2d}{\gcd(2d,C)}.                               \tag{4}
\]

This follows from `VM^{-1}=2^C (mod z)`.  Formula (4) makes explicit
that the successor side (`V,M`) must carry the part of the seed order
not absorbed by the component cost.

## Consequences for an escape family

For fixed transfer, `M` is bounded.  Consequently a family of components
whose seed roots satisfy `z -> infinity`, but whose reverse defects `V`
remain bounded, must have

\[
                         a/\gcd(a,C)\longrightarrow\infty.
\]

This is a branching analogue of the familiar resultant bound for one
unary relay.  It says that an exponentially thin abundance packet cannot
remain both arithmetically close to its leading dyadic term and phase-aligned
with the seed.

More quantitatively, a component with `A=2` necessarily has `C=a/2`:
`C=(B/A)a`, `gcd(A,B)=1`, and `0<C<a` force `B=1`.  It satisfies

\[
                         z\mid V^2+M^2.                  \tag{5}
\]

Thus `V >= sqrt(z-M^2)` whenever `z>=M^2`; for fixed transfer its defect grows at least on the square-root scale as `z` grows.  Similar
cyclotomic factorisations apply at every fixed value of `A`.

For any fixed positive integer `H`, at most `H-1` seed components can have
`A<=H`, because
each then has `C>=a/H`, while the total component cost is `a-floor(log2 D)<a`
for every fixed transfer `D>1`.  Therefore an escape using unboundedly
many seed components must place all but boundedly many of them in the
large-`A` regime: their costs share only a small gcd with the seed exponent.

These conclusions do not yet bound the number of terminals inside one
component, and large `A` makes (2) weak.  The remaining target is to combine
(1) or (4) with the Pratt no-collision equations, which constrain the prime
factors of the same successor side.

## Checked examples

The companion script checks the displayed divisibility examples and order annihilation, not primality or exact multiplicative order for the large root. Those properties have separate certificates in [the order-spectrum replay](erdos1052-v2-one-order-spectrum.md).

* The uncharged fork `1777 -> {7,127}` has `C=11`, `M=1`, `V=271` and
  divides `2^37+1`; (1) reads `1777 | 271^37+1`.
* The component `19 -> 5`, with `5+1=2*3`, has `C=3`, `M=3`, `V=5`
  and divides `2^9+1`; (1) reads `19 | 5^3+3^3`.
* The audited seven-terminal zero-charge tree has `C=195`, `M=1` and
  its root divides the seed at its exact half-order.  The same congruence
  holds there as well.
* The exceptional component `z=3`, `a` odd, `C=2`, `M=V=1` makes the
  binomial in (1) identically zero and satisfies the order equality (4).

Run `python3 erdos1052-component-seed-resultant.py`.
