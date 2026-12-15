# The Fermat-phase ladder behind saturated SCC columns

The reciprocal SCC happens to saturate the columns at

\[
 F_0=3,
 \qquad F_1=5,
 \qquad F_2=17.
\]

The resulting unary barrier is an instance of a general phase ladder.  This
note isolates that theorem and its limit: it forces longer simple ancestry
and new repeated seed origins, but does not by itself bound the binary
exponent or the determinant of a repeated component.

## Saturated Fermat columns force high order phase

Let `m\ge1`, and let `\mathcal H` be a forward-closed odd-row block in a
hypothetical even unitary perfect number. Suppose the columns at the Fermat primes

\[
 F_j=2^{2^j}+1
 \qquad(0\le j<m)                                   \tag{1}
\]

are filled exactly by odd rows of `\mathcal H`.  Let a simple prime row `R`
outside `\mathcal H` receive its unit column directly from the binary origin.
Write

\[
 d=v_2(\operatorname{ord}_R(2)).                    \tag{2}
\]

If `R\mid2^a+1`, then

\[
 v_2(a)=d-1.                                        \tag{3}
\]

If `1\le d\le m`, put `j=d-1`.  Equation (3) writes
`a=2^j u` with `u` odd, so

\[
 F_j=2^{2^j}+1\mid2^a+1.                            \tag{4}
\]

This adds a binary payment to the already full `F_j`-column.  Odd order is
not seed-eligible.  Therefore every compatible simple binary root satisfies

\[
 \boxed{v_2(\operatorname{ord}_R(2))\ge m+1.}       \tag{5}
\]

For the reciprocal SCC, `m=3`, recovering `d\ge4`.

## Unary consequence

Suppose the root reaches the block through a pure-simple unary chain and let
`k` be the maximal number of terminal cost-one edges.  Assume the node `y`
before that terminal run is `3\pmod4`; this holds for the `225503` feeder,
because the initial feeder and every prime produced by a non-unit cost have
that residue.  Then

\[
 R=2^k(y-1)+1,
 \qquad
 v_2(R-1)=k+1.                                     \tag{6}
\]

Final cost at least three gives odd order, final cost two gives `d=1`, and
`k=1` gives `d=2`.  For `k\ge2`, quadratic reciprocity gives

\[
 \operatorname{ord}_R(2)\mid\frac{R-1}{2},
 \qquad d\le k.                                    \tag{7}
\]

If `m=1`, equation (5) only requires `d\ge2`, and the `k=1`, `d=2`
case remains possible; only `k=0` is excluded. If `m\ge2`, equation (5)
requires `d\ge3`, so `k=1` is excluded and (7) applies. Thus every compatible
pure-simple unary ancestry has the piecewise bound

\[
 \boxed{
 k\ge
 \begin{cases}
 1,&m=1,\\
 m+1,&m\ge2.
 \end{cases}}                                      \tag{8}
\]

The conclusion is structural rather than quantitative in `a`: fixed `m`
only forces a fixed terminal-tail length.

## The next Fermat factor diverts into a repeated origin

Put `t=v_2(a)=d-1\ge m`.  Then

\[
 F_t\mid2^a+1.                                      \tag{9}
\]

Since `F_t\equiv2\pmod3`, at least one prime divisor `s` of `F_t` is
`2\pmod3`. Its column receives binary input. An odd row exponent would
make `3\mid s^{e_s}+1`, overfilling the saturated `3`-column.  Hence `e_s`
is even and `s` is a repeated binary-funded origin. It is distinct from the
simple unary chain and from every saturated Fermat base. In the reciprocal
SCC feeder application, all chain and block columns are then full, so `s` is
a genuinely new row outside them.

There is a stronger statement when `F_t` itself is prime.  Fermat numbers
satisfy

\[
 F_t\equiv2\pmod{F_j}
 \qquad(j<t).                                       \tag{10}
\]

For `0\le j<m`, the condition

\[
 F_j\mid F_t^e+1
\]

is equivalent to `v_2(e)=j`.  Avoiding all `m` saturated Fermat columns
therefore forces

\[
 \boxed{2^m\mid e_{F_t}.}                           \tag{11}
\]

If additionally `F_t\nmid a/2^t`, LTE gives

\[
 v_{F_t}(2^a+1)=1.                                  \tag{12}
\]

Column balance then requires at least `2^m-1` further odd-input valuation
copies at `F_t`.

For the reciprocal SCC (`m=3`):

* `d=4` forces `t=3`, the prime `F_3=257`, and `8\mid e_{257}`;
* `d=5` forces `t=4`, the prime `F_4=65537`, and
  `8\mid e_{65537}`;
* `d\ge6` still forces at least one new repeated seed origin from a prime
  factor of `F_t`, but (11) need not apply to an individual factor because
  `F_t` may be composite.

## Why this is not yet a determinant or uniform bound

The phase ladder moves every surviving simple ancestry into a system with
another repeated binary-funded origin.  It does not bound that origin's
base, exponent, successor component, or determinant.  Its even-exponent row
has dyadic cost one and abundance `1+s^{-e_s}`, which can be arbitrarily
close to one.  Thus neither a fixed positive abundance charge nor a growing
dyadic charge follows from (11).

Likewise, (5) constrains only the 2-adic part of an order; it supplies no
upper bound on the odd part or on `a`. The
[abstract stopped-SCC determinant countermodels](erdos1052-stopped-scc-determinant-countermodel-new.md)
show why aggregate cost and cut saturation cannot replace the missing
successor arithmetic. A uniform bound would need an additional
theorem controlling the new repeated origin's actual successors or charging
its required incoming valuations.

## Scope

The theorem applies only when the stated Fermat numbers are prime bases with
already saturated columns, and the unary statement assumes a pure-simple
chain with the residue condition in (6).  It proves a forced repeated origin,
not a contradiction and not a unitary-perfect-number bound.

[`erdos1052-fermat-phase-ladder-replay.py`](erdos1052-fermat-phase-ladder-replay.py)
checks the order phases, Fermat congruences, LTE examples, and exponent
divisibility for the reciprocal SCC case.
