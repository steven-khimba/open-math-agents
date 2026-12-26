# Four groups for a composite odd half-exponent

Use the notation of [Gims53](Gims53.md). Suppose a=2m tends to
infinity through solutions with m odd and composite and VH bounded.
After passing to a subsequence there are four disjoint groups of
roots and attached leaves. Each has infinitely many fixed ordinary
leaves, with indices distinct across all four groups. The exceptional
leaf bound (4) of Gims53 applies to their union.

## Splitting at the smallest prime

Write ℓ for the smallest prime factor of m and b=m/ℓ, so b≥√m.
As in [Signs47](Signs47.md), use aligned signs

    F_s(r) = 2^r+1+sχ(r)2^((r+1)/2),     χ(r)=(2/r),    s=±1.

The two signs are coprime, multiply to 4^r+1, and F_s(b) divides
F_s(m). Indeed, writing z=2^b and ℓ=2j+1, one has z²=−1 modulo
F_s(b), so z^ℓ+1=χ(ℓ)z^j(z+1) there by checking j modulo four.
The signed term transforms by the same multiplier.

For each sign take the two raw factors F with normalisation f=F/2^N

    F_s(b),                 N=b,
    F_s(m)/F_s(b),          N=m−b.

Distinct signs never overlap. A prime shared by the lower and
upper factors divides ℓ since the alternating quotient
(4^m+1)/(4^b+1) reduces to ℓ modulo 4^b+1. In that case the order
of two modulo ℓ is 4d with d dividing b and 4d≤ℓ−1. Every prime
of b is at least ℓ, forcing d=1 and ℓ=5. Conversely when ℓ=5 the
lower product contains five and lifting gives exactly one five in
the upper product. Both occurrences are on the same aligned sign.

Set P=5 for this upper factor in the overlap case and P=1 everywhere
else. The four F/P are pairwise coprime and account for every seed.
The omitted copy of five belongs to the lower group's full blocks.
For g=(b−1)/2 and x=2^(−g), both raw normalisations on each sign
have expansions

    f = 1 + εx + x²/2 + O(x³),        ε=±1.

Indeed the lower sign has ε=sχ(b), and the upper normalisation
is its reciprocal times 1+O(x³) since ℓ≥3. In particular these
bounds are uniform in ℓ. One can stabilise ε on the subsequence.

## Accounting and limits

Use every full block X_p for p dividing F/P as a root, and attach
every simple odd nonseed q dividing X_p+1. Such a q has only one
supplier by unitary perfection. Define

    X_p+1 = 2u_p ∏_{attached q} q,       q+1 = 2^j_q D_q,
    U = ∏_{roots} u_p ∏_{leaves} D_q,    J = (∏_{roots} X_p)/(F/P).

Here the coefficients are odd integers since seeds are 1 modulo
four and Y divides the odd part of n. For the product A of the
abundance ratios 1+1/X over the group, cancellation gives

    A f = 2^t PU/J,        t = #roots + Σ j_q − N.
    ∏ J = V ∏ P,          ∏ P ≤ 5,          ∏ U ≤ VH².

The products on the second line run over the four groups. The last
inequality is exactly (3) of Gims53 since the partition changes
neither the roots nor their leaves. For an individual group,
PJ≤5V since only the lower group receives the extra five and only
the upper group has P=5. Also gcd(P,J)=1 since J is supported on
the group's own roots.

Pass to a subsequence fixing P,J,U,t on every group, possible
since 1≤A≤2 and f tends to one. Diagonalise membership of every
fixed block and its role in the four groups. For a fixed root
the attached leaf set stabilises since it is drawn from the
divisors of a fixed integer. The number of exceptional leaves
(D_q>1) and of roots without leaves is uniformly bounded by the
bound on U, as each contributes at least three. In particular
the total number r of fixed exceptional leaves is finite. They
are distinct simple nonseeds with unique suppliers, so the proof
of (4) in Gims53 gives VH≥(7/36)9^r on the subsequence eventually.

In each group the abundance product over the fixed vertices is
exactly 2^t PU/J. Indeed ordinary leaves have a uniformly vanishing
reciprocal tail by distinct Mersenne indices. Exceptional leaves
and roots without leaves have bounded counts. For any cutoff L,
roots having a leaf above L can be charged injectively to such
leaves, which are smaller than their roots. Roots with nonempty
leaf sets entirely below or at L number at most L. First take L
large and then the root size cutoff large to obtain a uniformly
vanishing reciprocal tail for the roots as well. This justifies
passing to the limit in A.

## Excluding equality

Suppose a group has only finitely many fixed ordinary leaves.
Then all fixed vertices in it form a finite list since each fixed
root with leaves has its own fixed leaf. Remove this list from
each sufficiently late member. The remaining abundance times f
equals one exactly. Cancelling again gives PU'=J by oddness, with

    U' = ∏_{kept roots} u_p · ∏_{kept leaves} D_q
         · ∏_{removed roots} X_p · ∏_{removed leaves of kept roots} q.

All leaves of removed roots were removed. A removed root would
contribute more copies of its prime to U' than J contains, since
that prime divides F/P. If only leaves were removed, their primes
are absent from J. Hence nothing was removed.

Now Af=1 and the group is nonempty for large b, so f<1 and

    A = 1+x+x²/2+O(x³).

Every vertex has binary log size at least g−O(1). If J>1, a fixed
prime p dividing J is a seed of this group. Its full block has log
size O(log m) since V is bounded and lifting at the fixed order
of four modulo p gives ν_p(Y)=O(1)+O(log m). This contradicts
b≥√m. Thus J=1 and PU=1. Every root has a leaf and every leaf
is ordinary. An index j≤g would contribute at least x/(1−x) to
A−1, which is impossible for large g.

Finally every eligible index j>g is an odd prime. The sum of
2^(−j) over them is at most (2/3−1/32)x. If g+1 is even the odd
indices give at most x/3. Otherwise they give at most 2x/3 and
one of g+1,g+3,g+5 is composite by divisibility by three. Pair
each root with a distinct leaf q. The root is at least 2q−1, so

    ln A ≤ (3/2+o(1))(2/3−1/32)x,

contradicting ln A∼x. This proves the asserted infinitude in
all four groups.
