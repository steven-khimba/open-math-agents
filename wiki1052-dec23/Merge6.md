# A summable bound for the fraction a supplier sends to one recipient

**Conditional result.** Use the rational-point truncated Vojta input
of [ReverseRelations](ReverseRelations.md) and the function-field gcd
theorem cited below. The walk consequences additionally assume the
ancestry construction in [Backwards5](Backwards5.md). All logs are
binary. The payment bound itself needs just the line, curve and
product of two lines cases of the height input.

Let a = ν₂(n) tend to infinity through unitary perfect numbers with
log rad(n) ≤ Ca. Take an ultralimit. For every odd prime sequence u
of positive base rate write

    b_u = lim log u/a,       H_u = lim log X_u/a = e_u b_u,
    w_uv = lim ν_v(X_u+1) log v/a.

The full powers have height O(a) by the line inequality, so each
such u has a fixed exponent. There are countably many distinct
positive-rate prime sequences dividing n, identifying equal ones in
the ultrafilter, since every finite list has base sum at most C.

For any collection U of such suppliers, take **all** actual prime
recipients v of each u, including 2. Let

    A_u = lim Σ_v [ν_v(X_u+1) log v/a]⁴ / [log X_u/a]³.

Then

    Σ_{u∈U} A_u ≤ 139 C.                                           (1)

No bound on the number of recipients, the multiplicities or log n
is assumed. In particular U can consist of the entire odd ancestry
of one large return.

## Two suppliers sharing targets

For distinct u,r put G = lim log gcd(X_u+1,X_r+1)/a. We claim

    G³ ≤ 54 H_u H_r (b_u+b_r).                                     (2)

If u,r are algebraically independent over the rationals, the
[marked product estimate](ReverseRelations.md#an-independent-check-that-also-applies-to-dispersed-returns)
gives G ≤ b_u+b_r. Indeed the radical of the product of the shifts
costs at most their combined log minus the log gcd. Also G is at
most each of H_u,H_r. This proves (2) with constant one.

Otherwise take the smooth projective curve with function field
ℚ(u,r). It is geometrically integral since an algebraic element
over ℚ in the rational sequence field must be rational. The
sequence gives generic rational points on the curve by lifting
on the nonsingular affine open. Write λ > 0 for the height rate
per degree as in the [curve estimate](TerminalRadical.md#two-prime-estimate).
This comparison follows directly by bounding a divisor against
rational multiples of the pole divisor of u on both sides, using
positivity of degree after an arbitrarily small perturbation.

Let B be the reduced union of the poles of u,r. Its truncated
count has rate zero by integrality, since away from fixed bad
primes reduction at a pole would force a denominator. The curve
inequality gives 2g−2+deg B ≤ 0. Let S consist of the geometric
zeros and poles of u,r. Thus

    χ = 2g−2+|S| ≤ deg u + deg r = (b_u+b_r)/λ.

Take f = −u^{e_u}, h = −r^{e_r}. These S-units are multiplicatively
independent modulo constants even over the algebraic closure.
A constant monomial would be rational by geometric integrality,
impossible upon evaluation at distinct growing primes. Let D be
the common zero divisor of 1−f and 1−h, taking minimum orders.
The [Corvaja–Zannier function-field gcd bound, as stated in
Turchet, Theorem 3.2.9(i)](https://ricerca.mat.uniroma3.it/users/aturchet/files/PhD_Thesis-Turchet.pdf#page=78)
gives

    (deg D)³ ≤ 54 (deg f)(deg h) χ.

Every common zero lies outside S. Also G ≤ λ deg D. To see the
latter bound, the map (f,h) to the product of lines lifts to the
blow-up at (1,1), since the ideal of that point pulls back to the
invertible ideal of D on the curve. The exceptional divisor pulls
back to D. At a finite prime p its local height with the usual
integral model is the minimum of the two orders of 1−f and 1−h
times log p, because both coordinates at the sequence point are
integers. This follows also from the two blow-up charts, dividing
by the coordinate difference of smaller order. The archimedean
local height is bounded below away from the divisor. Summing and
using functoriality gives the claimed rate bound. Since
λ deg f = H_u and λ deg h = H_r, this proves (2).

## Summing at a recipient, then over suppliers

First count only payments of one copy to positive-rate targets.
Write q_uv = b_v/H_u, so 0 < q_uv ≤ 1. Call such an edge exceptional
if

    b_v³ > 135 H_u² b_u.

For fixed v, at most one exceptional supplier can have q_uv in
any one interval (2^{−j−1},2^{−j}] for j ≥ 0. Otherwise two such
suppliers u,r have 1/2 ≤ H_u/H_r ≤ 2 and (2) gives

    b_v³ ≤ G³ < (54/135) b_v³ (H_u/H_r + H_r/H_u) ≤ b_v³.

Thus the sum of b_v q_uv³ over exceptional suppliers at v is
at most (8/7)b_v. For the other edges q_uv³ ≤ 135 b_u/H_u,
so at each supplier their total cost is at most 135 b_u by
the output budget. Together these contributions are at most
(135+8/7) C.

For each fixed u the line inequality bounds the log of the
repeated part of X_u+1 by (b_u+o(1))a in the ultralimit, as in
[Backwards5](Backwards5.md#walk-probabilities). Thus all payments
of multiplicity at least two together have rate at most 2b_u.
Their contribution to A_u is bounded by the same amount, since
the largest fraction has upper limit at most one.

Finally there is no loss from passing to positive-rate targets
for the single copies. In decreasing order of those payments
the fraction outside the first m is individually at most
(1+o(1))/(m+1). Their total fourth-power contribution to A_u is
at most H_u/(m+1)³ in the limit. Each fixed position of positive
limiting size gives a positive-rate odd target. Let m grow
separately for each u, then sum the resulting bounds. This gives
(1) since 135+8/7+2 < 139.

## Consequences on either backwards walk

Assume one odd row z pays at least εa binary copies, and take
either walk in [Backwards5](Backwards5.md#occupation-bound).
The expected number of uses of an edge u→v in reverse is at
most F_uv/ε ≤ w_uv/ε. The expected visits to u are at most
H_u/ε. Hence with u = V_{i+1}, v = V_i,

    E Σ_i (w_uv/H_u)³ ≤ 139 C/ε,
    E Σ_i A_{V_i}/H_{V_i} ≤ 139 C/ε.                                (3)

Here the first sum uses the **original** supplier fraction even
for the cycle-deleted walk. In particular, if s_i = w_uv/H_u,
then almost surely

    L^{1/3} (∏_{i<L} s_i)^{1/L} → 0.

This is AM–GM on the summable cubes after dropping a fixed prefix
and then sending the prefix length to infinity.

For fixed k let T_k(u) be the limiting fraction of the full
supplier height paid to its k largest actual recipients. Hölder
gives T_k(u)⁴ ≤ k³ A_u/H_u. Thus almost surely on either walk

    Σ_i T_k(V_i)⁴ < ∞,       T_k(V_i) → 0.

More generally, if m_δ(u) is the smallest fixed number of
recipients taking a limiting fraction at least δ > 0, with
value ∞ if none exists, then

    E Σ_i m_δ(V_i)^{−3} ≤ 139 C/(ε δ⁴).

Consequently the geometric mean of these recipient counts over
the first L visits divided by L^{1/3} tends to infinity almost
surely. These estimates allow the large recipient lists to lie
outside the ancestry. The argument does not prove finiteness.
