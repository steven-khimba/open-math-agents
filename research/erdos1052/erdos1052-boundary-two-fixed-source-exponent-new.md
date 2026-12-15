# Boundary two gives an explicit repeated-exponent bound

The fixed-source boundary saving leaves a power-of-two exponent escape when
the actual boundary

\[
 K=|R|+|T|
\]

equals two.  Here `R` is the set of repeated odd prime bases and `T` is the
terminal set of the actual simple-supplier forest.  At this smallest possible
boundary, the full ledger closes that escape.  If `p^e` is a repeated odd row,
then

\[
 \boxed{e<3p}
\]

unless `p=3` and the binary row supplies two copies of `3`, in which case

\[
 \boxed{e<54}.
\]

In particular no sequence with `K=2` can contain a fixed repeated base whose
exponent tends to infinity.  This is a theorem about complete unitary perfect
numbers, not a local prime-row fragment.  It does not address `K>=3`.

## The only possible boundary shape

Let `N` be unitary perfect and let `a=v_2(N)`.  Use the established evenness
theorem, so `a>=1`.  Suppose `K=2` and that `p^e` is a repeated odd row;
thus `e>=2`.

First, `R` cannot contain two bases while `T` is empty.  A nonempty finite
simple forest has a terminal, so `T=0` would make the simple support empty.
The two odd bases would then be distinct repeated primes, at least `3` and
`5`.  Their unitary-abundance factors and the binary factor give

\[
 {\sigma^*(N)\over N}
 \le {3\over2}{10\over9}{26\over25}
 ={26\over15}<2,
\]

contradicting unitary perfection.  The same estimate also excludes the
smaller shape `|R|=1,T=0`.  Consequently

\[
 \boxed{R=\{p\},\qquad |T|=1.}                       \tag{1}
\]

The simple forest is therefore one directed path.  Indeed, two components
would have distinct terminals, and a fork cannot merge again because a
simple column has a unique supplier; hence a fork would also give at least
two terminals.

## The binary row is the entire exterior input

Consider the complete compressed group `G` of the repeated row `p^e`.  Every
odd prime factor of `p^e+1` is different from `p`.  It is therefore simple by
(1), and is a root of a simple component supplied directly by `p^e`.
There can be only one such root: two distinct roots have disjoint descendant
components by unique simple supply and would yield two terminals.

This root exists.  If `e` is even then `p^e+1` is `2 mod 8` and is greater
than two.  If `e` is odd and at least three, its quotient by `p+1` is an odd
integer greater than one.  Thus `p^e+1` has an odd factor in either parity.

The unique root and its complete descendant path use the sole terminal, so
every simple vertex belongs to `G`.  The binary row cannot supply a simple
prime: the root already receives from `p^e`, every later vertex already
receives from its simple predecessor, and an additional simple component
would have a second terminal.  Since `p` is the only repeated odd base, the
exact binary successor consequently has the form

\[
 \boxed{2^a+1=p^H},                                  \tag{2}
\]

where `H>0` is exactly the valuation entering the `p` column from outside
`G`.  In the usual compressed-group notation this is

\[
 H=e-V_{p,p}.
\]

## The exterior exponent is at most two

Equation (2) is elementary in this special base-two form.  Rewrite it as

\[
 (p-1)(1+p+\cdots+p^{H-1})=2^a.                     \tag{3a}
\]

If `H>1` is odd, the second factor is an odd integer greater than one, which
cannot divide a power of two.  If `H=2k` is even, then

\[
 (p^k-1)(p^k+1)=2^a.
\]

The two positive even factors are powers of two differing by two.  The only
such pair is `2,4`, so `p^k=3`, whence `p=3`, `k=1`, `H=2`, and `a=3`.
Together with the immediate case `H=1`, this gives

\[
 \boxed{
 H=1\quad\text{or}\quad (a,p,H)=(3,3,2).
 }                                                     \tag{3}

Notice that (3) concerns the exterior input, not the full exponent `e`: the
simple path may return further copies to `p`.

## Explicit bound for the repeated exponent

The established compressed-group size estimate is

\[
 e<3H{p^H\over O_G},                                  \tag{4}

where `O_G` is the odd output, with valuation multiplicity, from `G` to
repeated bases other than `p`.  There are no such bases under (1), so
`O_G=1`.  Substituting (3) into (4) gives

\[
 \boxed{
 H=1\Longrightarrow e<3p,
 \qquad
 (a,p,H)=(3,3,2)\Longrightarrow e<54.
 }                                                     \tag{5}

This proves the claimed bound.  For example the known unitary perfect number
`90=2*3^2*5` lies in the first case: `K=2`, `H=1`, and `e=2<9`.

## Scope and next obstruction

This removes the complete `K=2` fixed-growing-exponent branch, including the
power-of-two exponent shape left by primitive-layer cardinality.  It uses two
facts which fail as soon as the boundary grows:

1. the single terminal forces every simple row into the source group; and
2. the source is the only repeated odd base, so the binary successor is a
   pure power of that base and `O_G=1`.

For `K>=3`, the binary row may supply another simple component or repeated
base, and `G` may export to another repeated base.  Then neither (2) nor the
specialisation `O_G=1` follows.  The next genuine case is therefore `K=3`,
where the fixed-source boundary saving restricts exponent shapes but still
allows one additional boundary target.
