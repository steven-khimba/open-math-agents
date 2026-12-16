# Composite cover degree 16 is excluded

## Result and scope

Under the homogeneous binary radical hypothesis used in
[`covers.md`](covers.md), no fixed algebraic intruder component on the actual
(D=23) Pell conic has minimal degree (n=16). This is conditional and
fixed-branch only: it does not exclude varying witnesses or settle Erdős 938.

## Rigorous gate and exhaustive calculation

The unit-root theorem in [`outside.md`](outside.md) applies for
(14\le n\le22), so it applies at (n=16). Since (23\nmid2n), the
normalisation of [`small-covers.md`](small-covers.md) gives

\[
 W=F^2D^3,\qquad 2\deg F+3\deg D=64,
\]

with integral factors of constant term one and reciprocal or
signed-reciprocal reductions. The prior (d=0,2) exclusions leave precisely
(d=\deg D\in\{4,6,8,10,12,14,16,18,20\}).

[`dec16-residual.cpp`](dec16-residual.cpp) enumerates the factor with fewer
free reciprocal coefficients and obtains the other through the exact
logarithmic-derivative recurrence for (F^2D^3=1\pmod {Z^{16}}). Direct
multiplication checks both coefficient gaps. The complete result is

\[
\begin{array}{c|rrrrrrrrr}
d&4&6&8&10&12&14&16&18&20\\ \hline
\#&4&0&0&0&0&0&2&0&0.
\end{array}
\]

The expensive (d=12) case was split into eight disjoint residue shards;
every shard returned zero. Before this run, the same engine replayed all
degree-14 counts and all seven degree-14 residual pairs exactly.

[`dec16-degree16.py`](dec16-degree16.py) independently parses the six saved
pairs, checks degrees and coprimality, multiplies (F^2D^3), verifies both
gaps, and recomputes the linearised lift matrices. The four (d=4) pairs
have full rank (30/30) and residual period (2); the two (d=16) pairs
have full rank (24/24) and residual period (8). All augmented ranks agree.

## Deduction

For a hypothetical characteristic-zero branch, substitution (Z\mapsto
\zeta Z), with (zeta) of order (2) or (8), preserves the gaps,
normalisation and residual pair. Full rank gives lifting uniqueness, so the
exact factors have the same symmetry. Recovering (Q) shifts the support of
(W) by (-2n=-32). Its exponents consequently have gcd at least
(gcd(32,2)=2) or (gcd(32,8)=8), contradicting the minimality condition
(gcd(n,\operatorname{supp}Q)=1).

Thus no minimal degree-16 branch exists.

## Reproduction

```sh
clang++ -O3 -std=c++17 -Wall -Wextra dec16-residual.cpp -o /tmp/e938_residual
for s in 0 1 2 3 4 5 6 7; do /tmp/e938_residual 16 12 "$s" 8; done
for d in 4 6 8 10 14 16 18 20; do /tmp/e938_residual 16 "$d"; done
python3 dec16-degree16.py
```

The canonical enumeration is [`dec16-degree16-residual.log`](dec16-degree16-residual.log)
and checker output is [`dec16-degree16-check.log`](dec16-degree16-check.log).
