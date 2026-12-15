# A global frontier below one growing charged seed root

Fix an odd binary transfer `D>1`. Put

\[
 J=\Omega(D)
\]

and let `B=B(D)` be the fixed direct-layer least common multiple from
`erdos1052-charged-layer-determination.md`. This note combines three
existing ingredients:

- exact recovery of the binary exponent from charged half-orders;
- the cost-two bound for simple seed roots from
  `erdos1052-fixed-transfer-upper-seed.md`;
- the phase-defect resultant from
  `erdos1052-component-seed-resultant.md`.

The new conclusion is that the large half-order, exterior child mass,
and either linear descendant cost or large phase denominator can be
forced in the same charged component. No bound on branching, depth,
width or terminal count is assumed.

## Selecting by half-order

Let `U` be the charged simple seed roots. For \(z\in U\), put

\[
 t_z=\frac{\operatorname{ord}_z(2)}2.
\]

Exact charged-layer recovery gives

\[
 a\le B\prod_{z\in U}t_z,
 \qquad |U|\le J.                                      \tag{1}
\]

If \(a>B\), there is therefore a charged root `z` with

\[
 t:=t_z\ge\left(\frac aB\right)^{1/J}.                 \tag{2}
\]

Since the order `2t` divides `z-1`,

\[
 z\ge2t+1.                                             \tag{3}
\]

This selects by order, not merely by root size. The selected root and
its component may vary with the putative solution.

## The same root has exterior child mass

Write the exact successor of `z` as

\[
 z+1=2^{c_0}M_0Q,                                     \tag{4}
\]

where `M_0` is the repeated-prime output occurring at the root itself
and `Q` is the product of its immediate simple children. Thus
\(M_0\mid D\), while `M_0=1` is allowed if the component becomes
charged only farther down.

Every prime divisor of \(2^a+1\) has even order for base two. If
\(c_0\ge3\), then \(z\equiv7\pmod8\); the quadratic character of two
is positive and the order divides the odd integer \((z-1)/2\), a
contradiction. Hence

\[
 c_0\le2.                                              \tag{5}
\]

Equations (3)--(5) give the exact first-generation lower bound

\[
 \boxed{\quad
 Q=\frac{z+1}{2^{c_0}M_0}
 \ge\frac{t+1}{2D}
 \ge\frac{(a/B)^{1/J}+1}{2D}.
 \quad}                                                \tag{6}
\]

In particular, if

\[
 a>B(2D)^J,                                            \tag{7}
\]

then `Q>1`: the selected charged root is not terminal. If it has `m`
immediate simple children, at least one of them is at least

\[
 \left(\frac{(a/B)^{1/J}+1}{2D}\right)^{1/m}.          \tag{8}
\]

Under (7), if every immediate child is at most `Y>1`, their number is
at least

\[
 \frac{\log(((a/B)^{1/J}+1)/(2D))}{\log Y}.            \tag{9}
\]

The product statement (6) remains useful when the width is unbounded;
(8) and (9) only spell out the two possible distributions of that
mass.

## The root cannot directly supply an odd divisor of its half-order

The order also constrains the allocation of the repeated output at the
root. Since `2t` divides `z-1`, every odd prime dividing `t` is coprime
to `z+1`. Both `M_0` and `Q` are odd, so in particular

\[
 \gcd(M_0,t)=1,\qquad \gcd(Q,t)=1.                    \tag{9a}
\]

Let `D_t` be the largest divisor of `D` supported on primes not
dividing `t`. Because `M_0` divides `D`, (9a) gives `M_0` dividing
`D_t`. Moreover, when `t` is even, `z=1 mod 4` and therefore
`c_0=1`. Thus the first-generation bound sharpens to

\[
 Q\ge
 \begin{cases}
 (t+1)/D_t,&2\mid t,\\
 (t+1)/(2D_t),&2\nmid t.
 \end{cases}                                           \tag{9b}
\]

For example, if every prime divisor of `D` divides `t`, then `M_0=1`
and `D_t=1`; for `t>1`, the selected root necessarily has a simple
child. If an odd prime `r` divides both `t` and this component's total
repeated output `M`, then at least one **strict descendant** of `z`
supplies `r`. This last conclusion applies only to primes actually
supplied by the selected component; it does not say that the component
supplies every prime of `D`.

This restriction is uniform in the size and shape of the component. It
does not bound `t`: the repeated output may be supplied farther down,
and the selected half-order need not contain the prime support of `D`.
The elementary coprimality step has also been checked in Lean in
`erdos1052-root-order-coprime.lean` with only the usual three accepted
axioms.
`erdos1052-root-order-replay.py` checks the elementary restrictions for
10,030 finite prime/order/factor configurations. This regression is
not a proof of the unrestricted statement or an enumeration of complete
unitary perfect numbers.

## Bounded phase forces linear cost below that root

Take the complete simple descendant component of the selected root.
Let

\[
 C=\text{its total dyadic cost},\qquad
 M=\text{its total repeated output},\qquad
 V=2^CM-z.
\]

Then \(1<M\mid D\) and `V` is a positive integer. Put

\[
 g=\gcd(a,C),\qquad A=\frac ag.
\]

The total simple binary cost is
\(a-\lfloor\log_2D\rfloor<a\), so \(0<C<a\). Writing
\(j=C/g\) gives

\[
 \frac Ca=\frac jA,qquad 1\le j<A,qquad \gcd(j,A)=1. \tag{10}
\]

If \(A\le h\) for an integer \(h\ge2\), then

\[
 C\ge\frac ah.
\]

Together with (5), the cost strictly below the selected root is at
least

\[
 \boxed{\quad C-c_0\ge\frac ah-2.\quad}                \tag{11}
\]

Thus a bounded phase denominator cannot be realised by a short
low-cost appendage below the growing root: one charged component must
carry a fixed positive fraction of the full binary dyadic budget.

## Combined phase-defect-child frontier

The exact component resultant is

\[
 z\mid V^A-(-1)^jM^A,
\]

and its right side is nonzero for a charged component. Consequently

\[
 z\le2\max(V,M)^A.                                    \tag{12}
\]

Fix \(h\ge2\), and suppose

\[
 a>B\max\{D^{Jh},(2D)^J\}.                            \tag{13}
\]

There is a single charged seed component for which (2), (3), (6) and
one of the following hold:

\[
 \boxed{\quad A>h,\quad}                               \tag{14}
\]

or simultaneously

\[
 \boxed{\quad
 V>\left(\frac aB\right)^{1/(Jh)},
 \qquad C-c_0\ge\frac ah-2.
 \quad}                                                \tag{15}
\]

Indeed, if (14) fails, (11) gives the cost bound. From (2), (3) and
(12),

\[
 \max(V,M)\ge(z/2)^{1/A}
 >(a/B)^{1/(Jh)}.
\]

Condition (13) makes the last quantity greater than `D`; since
\(M\le D\), the maximum is `V`. This proves (15).

The result is global in two senses. The root is chosen using all
charged layers, and the total cost inequality converts its phase into
a share of the whole binary budget. It is localised in one physical
component, so its child product, descendant cost and defect cannot be
distributed among different charged roots.

## Interface with the one-path finiteness theorem

The Lean theorem `finiteOnePathSupports`, applied through
`erdos1052-fixed-transfer-one-path-bridge.md`, gives fixed-transfer
finiteness if the binary simple support stays within a uniformly
bounded number of vertices of one pure prime chain. The frontier above
does not establish that hypothesis.

Indeed, (6) is a lower bound for a product, not an upper bound for the
number of children. Equation (11) is a lower bound for the dyadic cost
below the selected root, whereas a one-path application needs a
uniform upper bound on the number of exceptional vertices. Equation
(15) gives an absolute defect whose relative abundance can tend to
zero. None of these three quantities bounds

\[
 \left|X_a\setminus P_a\right|
\]

for a pure chain \(P_a\) in the binary support \(X_a\).

Consequently the existing one-path theorem supplies a further exact
necessary condition: in any unbounded fixed-transfer family, for every
fixed `m` and all sufficiently far members, every pure prime chain
leaves more than `m` binary simple vertices outside it. This condition
coexists with (14) and (15); it does not choose between them.

Nor does the new frontier exclude either escape in
`erdos1052-fixed-transfer-dichotomy.md`. Infinitely many limiting
Mersenne terminals give an unbounded complement directly. In the
finite-terminal alternative, the surviving two or more infinite pure
tails have unbounded shorter length, again preventing a bounded
one-path complement. Bounds (6) and (15) do not limit the terminal
count or the shorter of two disjoint tails.

Thus a bridge to `finiteOnePathSupports` still requires a genuinely
new structural upper bound: either a uniform cap on vertices outside a
selected pure path, or uniform bounds on the number of forest starts
and on the shorter length of every pair of disjoint pure chains. The
phase-defect frontier alone provides neither.

## Exact limitations

This still does not bound `a`. In (14), a large phase denominator is
compatible with a component cost having small gcd with `a`. In (15),
the relative abundance charge is

\[
 \log\left(1+\frac Vz\right),
\]

which can vanish even when `V` is polynomial in `a`, because `z` may
be exponentially larger. The linear descendant cost in (11) may be
spread over arbitrarily many rows or concentrated far below the root.
Finally, (6) controls the product of immediate children, not their
number or their largest member without an additional width bound.

The next missing implication is therefore precise: show that a
charged component with the simultaneous burdens in (6) and (15)
must spend additional fixed transfer, collide in its simple Pratt
tree, or contribute a nonvanishing abundance gap. Alternatively, rule
out (14) for the selected large-half-order root using its detailed
layer index rather than component cost alone.
