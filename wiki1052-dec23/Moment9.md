# A fourth moment for all visible full powers

Assume the conditional pairwise gcd estimate [Merge6 (2)](Merge6.md)
and rational abc. Take a=ν₂(n) tending to infinity in unitary
perfect numbers with lim log₂ rad(n)/a ≤ C along an ultrafilter.
As there, let b_u be a positive limiting prime log divided by a
and H_u=e_u b_u. There is no tightness, path, or total log
height hypothesis.

    Σ_u H_u⁴ ≤ 4000 C⁴.                                             (1)

This concerns full row heights, distinct from the fourth moment
of normalised payments in Merge6. Only positive-rate bases occur
in (1). It does not interchange the sum and the ultralimit.

## Proof

The line inequality gives H_u≤C and log radical rate of X_u+1
at least H_u−b_u. Rows with b_u≥H_u⁴/(3456 C³) contribute at
most 3456 C⁴ by summing b_u. Group the others into bands
h/2 < H_u ≤ h for h=C/2^j, j≥0. Write S_u for the prime support
of X_u+1, with weight μ given by limiting log radical divided
by a. All these supports lie in the support of n.

For distinct remaining rows in one band the pair bound gives

    μ(S_u ∩ S_v)³ / (H_u H_v)³
       ≤ (54/3456) ((H_u/H_v)²+(H_v/H_u)²) / C³
       ≤ 1/(8 C³).

For a finite selection in the band let B=Σ H_u. By weighted
Cauchy–Schwarz on the sum of the support indicators,

    (1−1/3456)² B² ≤ C (B + B²/(2C)).

Indeed each diagonal term is at most H_u, and ordered off-diagonal
pairs cost at most H_u H_v/(2C). These estimates use only finite
lists and pass to limits directly. Thus B≤3C independently of
the selection. The fourth powers in that band sum to at most
3C h³. Summing over j proves (1).

## Path consequences

Any directed or reversed random walk with expected visits at
u bounded by H_u/c, for fixed c>0, satisfies almost surely

    Σ_visits H_u³ < ∞,       Σ_visits 1/e_u < ∞.

Indeed the expectations are bounded by (1) divided by c and
C/c respectively. Hence on all but o(L) of the first L visits,

    H_u ≤ L^(−1/3),      e_u ≥ L,      b_u ≤ L^(−4/3).

For a summable sequence only o(L) terms among its first L
can exceed 1/L by discarding a fixed initial segment and then
taking its remaining sum arbitrarily small. The bounds hold
also with arbitrarily small fixed multipliers in the upper
bounds and arbitrarily large ones in the lower bound.

This applies to both [backwards walks](Backwards5.md) under
the hypotheses there and both [forward walks](Rotation9.md)
under tightness. For the natural forward walk, at least
(1/2−o(1))L visits have subdivision index N_v>L^(11/6−ε)
for each fixed ε>0, since N_v=d_v/b_v. In the backwards case
the fourth moment also gives a direct weaker ball bound.
Every layer with total height at least c and cardinality m_i
contributes at least c⁴/m_i³ to (1), so Σ_i m_i^(−3) is finite.
The stronger ball estimate of [Growth6](Growth6.md) uses more
of the graph.
