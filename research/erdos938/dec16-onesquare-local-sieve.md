# A local quadratic-residue sieve for the one-square branch

This gives an unconditional necessary condition for the live wiki leaf
`Erdos938.erdos_938.R1.H2.R2.H1`.  It concerns a clean three-term
progression with exactly one square. It is structural progress, not a bound.

Write each powerful number canonically as `r^2*u^3`, with `u` squarefree.
Call the nonsquare cores from left to right `u,v`; both exceed one.

## Basic local sieve

For every odd prime below, the condition says the displayed argument is a
nonzero quadratic residue modulo that prime.

| location of unique square | `p | u`, `p` not in `v` | `p | v`, `p` not in `u` |
| --- | --- | --- |
| first | `(-v/p)=1` | `(2u/p)=1` |
| middle | `(2v/p)=1` | `(2u/p)=1` |
| last | `(2v/p)=1` | `(-u/p)=1` |

For example, in the middle-square case, `3 | u` forces `v = 2 (mod 3)`;
`5 | u` forces `v = 2` or `3 (mod 5)`.  No coprimality assumption or removal
of a common factor is needed in this version.

Here is the full strengthened middle-square rule. If an odd `p` divides both
squarefree endpoint cores, write `u=p*u0`, `v=p*v0`. Then

\[
\left(\frac{-u_0v_0}{p}\right)=1.
\]

There is also a useful 2-adic orientation rule for a middle square.  Write
the terms as `A < X^2 < C`, and retain `u,v` for the left and right cores.
If `2 | u` and `2` does not divide `v`, then

\[
 v_2(A)=v_2(X^2)+1<v_2(C).
\]

If only `v` is even, reverse left and right. If both cores are odd, then
`v_2(A)=v_2(C)<v_2(X^2)+1`.  This supplements the odd-prime sieve rather
than being a Legendre-symbol consequence.

## Proof for a middle square

Write the equation as

\[
r^2u^3+s^2v^3=2X^2.
\]

Suppose first that `p | u` and `p` does not divide `v`. Put
`alpha=v_p(r^2u^3)`, `beta=v_p(X^2)`, and `gamma=v_p(s^2v^3)`.
Then `alpha` is odd while `beta,gamma` are even. In a sum of two integers of
unequal valuation, the valuation is their minimum. Since the valuation of
the right side is the even number `beta`, `alpha` cannot be the strict
minimum. Hence `gamma=beta<alpha`; this also includes the case beta=gamma=0.
Divide by `p^gamma` and reduce modulo `p`. Dividing further by the unit
`v^2(s/p^(gamma/2))^2` gives

\[
v=2\left(\frac{X/p^{\beta/2}}{v(s/p^{\gamma/2})}\right)^2\pmod p,
\]

so `2v` is a square. Interchanging the endpoints proves the other unshared
core condition.

If `p` divides both cores, `alpha` and `gamma` are odd. They must be equal,
since otherwise their smaller value would be the even `beta`. After division
by their common power of `p` and reduction, the two remaining endpoint units
sum to zero. Their quadratic characters are respectively `(u0/p)` and
`(v0/p)`, up to squares; therefore `(-u0*v0/p)=1`.

For a square at either endpoint, the same valuation split and one reduction
of the corresponding equation proves the appropriate row of the table.

For the 2-adic rule, `v_2(2X^2)=v_2(X^2)+1` is odd.  If only the left core
is even, the left endpoint has odd valuation and the other endpoint has even
valuation.  The left one must therefore be the minimum valuation in the sum,
which proves the displayed equality and strict inequality.  The other cases
are symmetric; with two odd cores, unequal endpoint valuations would make the
sum have even valuation, so they are equal and strictly below the right side.

Multiplying the two unshared middle-square conditions gives no further global
obstruction. For odd coprime `u,v`, quadratic reciprocity shows that
`(2v/u)(2u/v)=1` is precisely the mod-8 compatibility already forced by the
progression: `u+v=2 (mod 8)` when `X` is odd, and `u+v=0 (mod 8)` when `X`
is even and both endpoints are odd. The new content is therefore primewise,
not its Jacobi-product consequence.

The no-intervening hypothesis supplies sharp square gaps. With sole middle
square `X^2` and common difference `d`, `d <= 2X-2`. With sole first square,
`d <= X`; with sole last square, `d <= X-1`.

## Exact audit

`dec16-onesquare-local-sieve.py` independently enumerates all canonical
`r^2*u^3` values in the closed interval of every row in `triples.csv`, then
checks the table. It confirms all 31 exact triples through first term `10^16`;
the single square occurs first/middle/last in `4/18/9` cases.

```sh
python3 dec16-onesquare-local-sieve.py
```

The finite computation does not prove a bound. The sieve is local and leaves
the global simultaneous choice of the squarefree cores unresolved.
