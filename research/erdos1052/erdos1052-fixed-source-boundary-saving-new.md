# A fixed repeated source saves one boundary slot

This note sharpens the exponent-complexity side of the bounded-boundary
argument for one repeated odd source.  The saving is elementary but global:
the source prime itself occupies one repeated-boundary slot and can never be
one of its own primitive successor primes.  Hence the primitive layers inject
into the *other* repeated bases and the simple terminals, not into the whole
boundary.

It gives stronger restrictions on a fixed repeated prime whose exponent tends
to infinity.  It does not bound the dyadic part of that exponent and therefore
does not prove the uniform binary-exponent theorem.

## Set-up

Let `N` be a unitary perfect number.  Let `R` be its set of repeated odd
prime bases and let `T` be the terminal vertices in the complete simple-prime
supplier forest.  Put

\[
 K=|R|+|T|.
\]

Fix a repeated odd row `p^e`, and write

\[
 e=2^s m,\qquad m\text{ odd}.
\]

For every divisor `d | e` with `e/d` odd and `d>=2`, the locally checked
plus-factor Bang--Zsigmondy theorem gives a prime `r_d` such that

\[
 r_d\mid p^d+1\mid p^e+1,
 \qquad \operatorname{ord}_{r_d}(p)=2d.              \tag{1}
\]

The primes `r_d` are distinct because their orders are distinct.  The exact
unitary valuation identity makes each `r_d` a physical odd prime base of
`N`.  Also `r_d != p`, since `p` does not divide `p^e+1`.

## Boundary injection

If the physical base `r_d` is repeated, assign the layer `d` to
`r_d in R \ {p}`.  If `r_d` is simple, assign it to any terminal descendant
of its complete simple-supplier component.

This assignment is injective.  Repeated representatives are already distinct.
The repeated and terminal targets are disjoint because terminals are simple.
Finally, simple representatives belonging to different layers are distinct
simple children of the same repeated source row.  Their descendant components
cannot merge: a merged simple column would have two suppliers.  Equivalently,
if two such roots lay on one supplier chain, the lower one would receive from
its immediate simple predecessor on that chain and also directly from `p^e`;
these are distinct suppliers, contradicting its exact incoming valuation one.
Thus their terminal descendants are distinct.

Consequently

\[
 \boxed{
 \#\{d:d\mid e,\ e/d\text{ odd},\ d\ge2\}
 \le |R|-1+|T|=K-1.
 }                                                     \tag{2}
\]

This is the promised one-slot saving.  It uses a complete unitary-perfect
ledger, not merely a local factorisation of `p^e+1`.

## Exact exponent consequences

If `s>=1`, the indices in (2) are exactly

\[
 d=2^s u\quad(u\mid m),
\]

so there are `tau(m)` of them.  If `s=0`, every divisor of `e=m` has odd
coindex and only `d=1` is omitted.  Hence

\[
 \boxed{
 \begin{array}{ll}
 s\ge1:& \tau(m)\le K-1,\qquad \Omega(m)\le K-2,\\[2mm]
 s=0:& \tau(e)\le K,\qquad \Omega(e)\le K-1.
 \end{array}}
                                                               \tag{3}
\]

Here `Omega` counts prime factors with multiplicity, and the second inequality
in each line uses `tau(n)>=1+Omega(n)`.  In particular a unitary perfect number
with a repeated odd row has `K>=2`.

For every odd prime `l`, (3) also gives the pointwise improvements

\[
 s\ge1\Longrightarrow v_l(e)\le K-2,
 \qquad
 s=0\Longrightarrow v_l(e)\le K-1.                  \tag{3a}
\]

These save one unit in the odd case and two in the even case over the
corresponding direct use of the common-boundary component-valuation estimate.

At the first two boundary widths the allowed shapes are especially narrow:

* If `K=2`, every even repeated exponent is a power of two, while every odd
  repeated exponent greater than one is prime.
* If `K=3`, the odd part of an even repeated exponent is one or a prime, while
  an odd repeated exponent is prime or the square of a prime.

These are necessary shape restrictions, not existence assertions.

## Consequence for a growing exponent at a fixed base

Consider a sequence of unitary perfect numbers with `K<=B`, containing one
fixed repeated base `p` with exponent `e -> infinity`.

On an even-exponent subsequence, write `e=2^s m`.  Equation (3) gives
`Omega(m)<=B-2`.  Therefore either

\[
 2^s\ge\sqrt e,
\]

or, when `B>2` and `m>1`,

\[
 \boxed{P^+(m)>e^{1/[2(B-2)]}.}                       \tag{4}
\]

Indeed, in the second case `m>sqrt(e)` and
`m<=P^+(m)^{Omega(m)}<=P^+(m)^{B-2}`.  For `B=2`, (3) instead says
exactly `m=1`.

On an odd-exponent subsequence,

\[
 \boxed{P^+(e)\ge e^{1/(B-1)}}                        \tag{5}
\]

because `Omega(e)<=B-1`.

Thus the growing fixed-source alternative from
`erdos1052-bounded-boundary-tail-or-exponent-dichotomy-new.md` is narrower
than the earlier `Omega<=B`, `tau<=B+1` estimate: growth comes from a large
dyadic part or from a moving odd exponent prime under the up-to-two-slot
sharper multiplicity budget (3).

## Remaining obstruction

The saving cannot by itself exclude the power-of-two phase.  When
`e=2^s`, (2) requires only one top primitive representative, regardless of
how large `s` is.  That representative may be a moving repeated base, or a
simple root whose descendant component terminates at one of the bounded
boundary vertices.  Likewise, a single moving odd exponent prime is
compatible with (4)--(5).

A finish must therefore control the ancestry or cross-transfer generated by
those moving primitive representatives.  Primitive-factor cardinality alone,
even with the source-slot saving, cannot bound the fixed source exponent.
