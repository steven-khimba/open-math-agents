# Reciprocal primitive sinks defeat a local base-rank descent

This note records a local arithmetic obstruction to iterating the
[large-order rank escape](erdos1052-large-order-rank-escape.md) through
the repeated recipients in
[`erdos1052-funded-layer-export-new.md`](erdos1052-funded-layer-export-new.md).
An arbitrarily large primitive recipient can return an arbitrarily large
valuation to the original fixed base, while both proposed rows have dyadic
cost one.  The construction is **not** a unitary-perfect ledger or even a
complete physical capacity fragment; the precise missing column conditions
are stated below.

## The reciprocal divisibility construction

Fix an odd prime

\[
 p\equiv3\pmod4.
\]

For every integer `K>=1` and every real `X>0`, there is a prime

\[
 r>\max\{X,p^{K+1}\}
\]

such that, for a positive even integer `d`,

\[
 \operatorname{ord}_r(p)=2d,\qquad
 r\mid p^d+1,\qquad
 v_p(r^p+1)=K+1.                                      \tag{1}
\]

Moreover

\[
 v_2(p^d+1)=v_2(r^p+1)=1.                            \tag{2}
\]

To construct `r`, use the simultaneous residue conditions

\[
 r\equiv p^K-1\pmod {p^{K+1}},
 \qquad
 r\equiv1\pmod4.                                     \tag{3}
\]

The resulting class is coprime to `4p^(K+1)`: it is odd and is `-1`
modulo `p`.  Dirichlet's theorem therefore supplies arbitrarily large primes
in the class, so the stated lower bound on `r` may be imposed.

Equation (3) gives

\[
 v_p(r+1)=K,
 \qquad r\equiv-1\pmod p.                            \tag{4}
\]

Since `r=1 mod 4`, quadratic reciprocity and `p=3 mod 4` give

\[
 \left(\frac p r\right)
 =\left(\frac r p\right)
 =\left(\frac{-1}p\right)=-1.                       \tag{5}
\]

Put `ord_r(p)=2d`.  Then `p^d=-1 mod r`.  More precisely, if
`r-1=2^s m` with `m` odd, Euler's criterion in (5) says that the order
divides `r-1` but not `(r-1)/2`.  Hence

\[
 v_2(\operatorname{ord}_r(p))=s.
\]

Here `s>=2` because `r=1 mod 4`, so `d` is even.  Thus `r` is a primitive
prime divisor at the plus layer `p^d+1`: its order is exactly `2d`.
The size condition on `r` also gives

\[
 r\le p^d+1,\qquad r>p^{K+1},\qquad d\ge K+1.       \tag{6}
\]

Indeed `d<=K` would give `p^d+1<=p^K+1<p^(K+1)<r`.

Because `d` is even, `p^d=1 mod 8`, proving the first equality in (2).
For the reverse divisibility, odd-prime lifting applied to (4) gives

\[
 v_p(r^p+1)=v_p(r+1)+v_p(p)=K+1.                    \tag{7}
\]

Finally `r=1 mod 4` and `p` is odd, so `r^p+1=2 mod 4`, proving the
second equality in (2).

Consequently the two proposed repeated rows `p^d` and `r^p` exhibit the
reciprocal direct divisibilities

\[
 p^d\longrightarrow r,
 \qquad
 r^p\longrightarrow p^{K+1},                         \tag{8}
\]

where the first recipient is primitive and both donor rows cost one
dyadic unit.

## Both directed weights can be arbitrarily large

The first arrow in (8) has log weight at least `log r`; the second has
log weight `(K+1)log p`.  Given any `A>0`, first take `K` so that

\[
 (K+1)\log p>A,
\]

and then choose the Dirichlet prime with `r>exp(A)`.  Both directed
weights are then greater than `A`, although the two displayed row costs
remain one.

For any fixed `lambda>1`, `r` may also be chosen with `r>p^lambda`.
Thus the arrow from the fixed base `p` to `r` can be a good upward
rank edge, followed immediately by the bad downward edge from `r` to
`p`.  The receiving row `r^p` is a moving low-exponent sink: its exponent
is the fixed number `p`, so it fails every large-exponent condition
`e_r>=C_0 r^B` once `r` is large.  This is exactly where the current
rank-escape iteration stops.

## Fixed examples at `p=3`

The following primes use the residue class (3).  The table records the
exact order half `d`, the primitive incoming valuation
`c=v_r(3^d+1)`, and the return valuation.

| `K` | `r` | `d=ord_r(3)/2` | `v_r(3^d+1)` | `v_3(r^3+1)` |
|---:|---:|---:|---:|---:|
| 1 | 29 | 14 | 1 | 2 |
| 2 | 89 | 44 | 1 | 3 |
| 3 | 269 | 134 | 1 | 4 |
| 4 | 809 | 404 | 1 | 5 |

In every row of the table, both `3^d+1` and `r^3+1` have dyadic
valuation one.  These are fixed numerical witnesses only; the theorem
uses Dirichlet's theorem to obtain arbitrarily large `r` for every `K`.

## The essential capacity caveat

The construction proves divisibilities, not a valid physical subsystem.
Put

\[
 c=v_r(p^d+1)\ge1.
\]

If the proposed exponent at `r` is `p`, then its column has capacity only
`p`.  Nothing above proves `c<=p`; a prime with `c>p` would already
oversupply that column.  When `c<=p`, the construction still leaves
`p-c` copies of `r` to be supplied by other rows.  At the base `p`, (6)
prevents oversupply by the displayed return, but the column still needs

\[
 d-(K+1)
\]

additional copies.  Every other odd factor of `p^d+1` and `r^p+1` also
needs its own valid row and incoming column, and no binary seed or global
abundance identity has been supplied.

Therefore (8) is not claimed to occur inside a unitary perfect number,
nor is the infinite Dirichlet family claimed to be a family of physical
capacity fragments.  It establishes only the following negative result:
primitive-recipient status, base ascent, quadratic reciprocity, return
valuation, and dyadic row cost do not by themselves prohibit immediate
recycling through a moving low-exponent repeated sink.  Any closure of the
repeated-recipient alternative must use the missing global column supply
or an equivalent component-cut constraint.
