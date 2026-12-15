# Boundary three: saturation of the two primitive-layer slots

This note treats the first boundary width not covered by the explicit
boundary-two argument.  Let `N` be a unitary perfect number, let `R` be its
repeated odd prime bases, let `T` be the terminal vertices of its actual
simple-supplier forest, and suppose

\[
 K=|R|+|T|=3.                                         \tag{1}
\]

Fix a repeated row `p^e`.  The fixed-source boundary injection associates
each eligible plus-factor primitive layer of `p^e` injectively to

\[
 (R\setminus\{p\})\sqcup T.                           \tag{2}
\]

The target in (2) has exactly two elements.  This note analyses the
**saturated case**, in which `p^e` has two eligible layers.  It gives an
explicit exponent bound in the one-repeated-base shape and a rigid coupled
system in the two-repeated-base shape.  It does not exclude the remaining
one-layer exponent shapes.

The inputs inherited from the earlier work are the fixed-source injection,
the elementary classification of `2^a+1=p^H`, and the compressed-group
estimate.  The deductions below which are special to `K=3` are the boundary
shape split, exhaustion of the terminal slots under two-layer saturation,
and, in the two-repeat shape, the second source's one-layer restriction and
the resulting reciprocal primitive orders.

## The only boundary shapes

The simple support is a finite forest, so it is empty when `T` is empty.
The shape `|R|=3, |T|=0` is impossible.  Indeed, every repeated exponent is
at least two, and the three smallest possible odd bases are `3,5,7`; hence

\[
 {\sigma^*(N)\over N}
 \le {3\over2}{10\over9}{26\over25}{50\over49}<2,
\]

contrary to unitary perfection.  Therefore (1), in the presence of a
repeated odd row, has only the shapes

\[
 (|R|,|T|)=(1,2)\quad\hbox{or}\quad(2,1).             \tag{3}
\]

## What saturation means

Write `e=2^s m`, with `m` odd.  The eligible indices are the divisors
`d|e` with `e/d` odd and `d>=2`.  There are exactly two of them precisely in
the following cases:

\[
 \begin{array}{ll}
 s\ge1:&m=\ell\text{ is an odd prime},\\
 s=0:&e=\ell^2\text{ for an odd prime }\ell.
 \end{array}                                          \tag{4}
\]

For each index `d`, choose the established primitive prime `r_d`, so that

\[
 r_d\mid p^d+1\mid p^e+1,
 \qquad \operatorname{ord}_{r_d}(p)=2d.              \tag{5}
\]

The two `r_d` are distinct and neither is `p`.  Because (2) is an injection
between two-element sets, it is a bijection in the saturated case.

Two simple roots directly supplied by `p^e` have disjoint simple-descendant
components.  If their components met, the first common simple column would
have two incoming suppliers.  If one root lay below the other, it would
receive both from `p^e` and from its immediate simple predecessor.  Thus
distinct simple primitive representatives have distinct terminal
descendants.

## One repeated base: an explicit bound

Suppose first that

\[
 R=\{p\},\qquad |T|=2.                                \tag{6}
\]

Both primitive representatives in (5) are simple.  Their two disjoint
components use both elements of `T`.  Every simple component has a terminal,
so there is no third simple component.  In particular every simple root
directly supplied by `p^e` lies in one of these two components, and their
complete descendants form the entire simple support.

The binary row cannot supply a simple column.  Every existing simple column
already has its unique supplier inside one of the two source components,
while a new binary simple root would create a third component and hence a
third terminal.  Since `p` is the only repeated odd base, the exact binary
successor is therefore

\[
 \boxed{2^a+1=p^H}                                    \tag{7}
\]

for some `H>0`.  This `H` is exactly the exterior input to the complete
compressed group of `p^e`: every nonbinary odd row belongs to that group.

The elementary factorisation of `p^H-1=2^a` used in the boundary-two proof
gives

\[
 H=1\quad\hbox{or}\quad(a,p,H)=(3,3,2).              \tag{8}
\]

There is no repeated base other than `p`, so the group's external odd output
is `O_G=1`.  The established compressed-group size estimate

\[
 e<3H{p^H\over O_G}                                  \tag{9}
\]

now yields

\[
 \boxed{
 e<3p\quad\hbox{or}\quad (p=3\text{ and }e<54).
 }                                                     \tag{10}

Consequently, for a fixed `p`, neither saturated exponent family in (4) can
grow without bound in the one-repeated-base `K=3` shape.  Any fixed-`p`
growing-exponent sequence in this shape must eventually have only one
eligible layer, hence

\[
 \boxed{e=2^s\quad\hbox{or}\quad e=\ell
        \text{ is an odd prime}.}                     \tag{11}

This leaves precisely the two one-layer escapes already visible in the
fixed-source boundary count.

## Two repeated bases: the coupled survivor

Suppose instead that

\[
 R=\{p,q\},\qquad |T|=1.                              \tag{12}
\]

Saturation of (2) says that one primitive representative is the other
repeated base `q`, while the other is simple and its component uses the sole
terminal.  Thus every simple vertex belongs to the complete compressed group
of `p^e`.  No binary simple root is possible, and the binary successor has
the exact support

\[
 2^a+1=p^{h_0}q^{j_0},
 \qquad h_0,j_0\ge0,\quad h_0+j_0>0.                 \tag{13}

Write `q^f` for the other repeated row.  It cannot supply a simple prime:
such a prime would either be a new simple component, giving a second
terminal, or would already lie in the `p^e` component and receive a second
supplier.  Also `q` never divides `q^f+1`.  Therefore every odd factor of
`q^f+1` is `p`, and

\[
 \boxed{q^f+1=2^c p^A}                               \tag{14}

with `A>0`.  Positivity follows because `f>=2`: for even `f`, `q^f+1>2` is
`2 mod 8`; for odd `f>=3`, the odd quotient of `q^f+1` by `q+1` is greater
than one.

Moreover `q` is one of the primitive primes in (5), so for one of the two
indices `d` from (4),

\[
 \operatorname{ord}_q(p)=2d,\qquad q\equiv1\pmod{2d}.\tag{15}

There is a second primitive-layer restriction which does not appear in the
boundary-two argument.  Apply the plus-factor primitive-divisor theorem to
`q^f+1`.  Equation (14) says that every odd primitive representative must be
the single base `p`.  Representatives belonging to distinct eligible
indices are distinct, so `q^f` has at most one eligible index.  Since `f>=2`,
this forces

\[
 \boxed{f=2^t\ (t\ge1)\quad\hbox{or}\quad
        f=L\text{ is an odd prime}.}                 \tag{16}
\]

In both cases the sole eligible index is `f`, and its primitive representative
is `p`.  Consequently

\[
 \boxed{\operatorname{ord}_p(q)=2f,\qquad
        p\equiv1\pmod{2f}.}                          \tag{17}
\]

The support equation (14) sharpens accordingly.  If `f=2^t`, then its exact
dyadic valuation is one and

\[
 q^f+1=2p^A.                                         \tag{18}
\]

If `f=L` is odd prime, `p` cannot divide `q+1`, because its order is `2L>2`.
Thus

\[
 q+1=2^c,\qquad {q^L+1\over q+1}=p^A.               \tag{19}
\]

In particular `q` is Mersenne in the odd-exponent branch.  No assertion that
the prime-power quotient in (18) or (19) is impossible is needed here.

The complete `p^e` group exports at least one copy to `q`; hence `O_G>=q`.
If `H=e-V_{p,p}>0` is its exterior input, (9) gives the strict additional
constraint

\[
 \boxed{e<3H{p^H\over q}.}                            \tag{16}

Equations (13)--(16) are the exact surviving saturated system.  Unlike the
one-repeated-base case, they do not bound `H`: the `q^f` row itself can supply
copies to `p`, and the binary row can use both repeated bases.  Thus (16) is
a genuine quantitative restriction, but not a finiteness proof.

## Scope

The new conclusion is the saturation split:

* in the `(|R|,|T|)=(1,2)` shape, the two-layer exponent cases are explicitly
  bounded at every fixed repeated base;
* in the `(2,1)` shape, saturation forces the coupled equations
  (13)--(16), including a pure `p`-supported successor for the second repeated
  row.

The remaining `K=3` work is therefore concrete.  For one repeated base it is
enough to control the one-layer exponents `2^s` and odd primes.  For two
repeated bases one must exclude or bound the coupled system (13)--(16).  No
claim is made for `K>3`, and no local fragment is treated as a complete
unitary perfect number.
