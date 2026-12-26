# Large groups require either outside input or high multiplicities

Let n be unitary perfect. Use the stops and first-stop paths of
[CollectiveReturns](CollectiveReturns.md). Let S be any nonempty
set of r odd stops, and H the binary log of the product entering
S from outside it. Transfers between members of S cancel. For
each p in S put

    h_p = Ω(oddpart(ν_p(n))),
    K_pq = max(1, largest number of copies of q in one payment
                  from the group of p),      q in S excluding p,
    D_p = [h_p − 3r − ∑_{q≠p} log₃ K_pq]₊.

The group includes p and its unsplit descendants up to the
next stop. Count each prime factor of the exponent with
multiplicity in h_p. The maximum in K_pq is over individual
suppliers, even if several suppliers pay q in the same layer.
With N=∑h_p>0 and λ=276/167 we have

    (log 3)/(2r) ∑ D_p²
      ≤ (log λ)(H+1) + N log(128(r+1)(1+(H+1)/N)).            (1)

In particular, for fixed r, if all these cross payments have
bounded multiplicity and max h_p grows, then

    H ≥ (1−o(1)) (log 3)/(2r log λ) ∑ h_p².

There is no bound on the sizes of the primes. In place of
bounded multiplicity it suffices to have
∑_{q≠p} log K_pq=o(h_p) whenever h_p grows.

## One large exponent

For just one p we can replace N by h_p and keep just D_p²
on the left of (1). When ν_p(n)=bℓ^J with ℓ an odd prime,
we can use only those J factors and replace 3 by ℓ throughout,
including in the definition of D_p. Thus for fixed r and
H=o(J² log ℓ),

    ∏_{q∈S excluding p} K_pq ≥ ℓ^((1−o(1))J).                (2)

In particular some single supplier must pay some q at least
ℓ^((1−o(1))J/(r−1)) copies when r≥2. For r=1 the assumed
small H is impossible. The product in (2) is also bounded by
the product of the exponents at the other members of S.
This strengthens the large-payment conclusion of
[LayerTransfers](LayerTransfers.md) by separating the size
of a prime from the number of copies.

The same conclusion holds for the **k-th largest** payment
to each q, with missing entries replaced by one, for any
k=o(J). Indeed discard the layers containing the first k−1
payments to each q, breaking ties arbitrarily. This removes
at most (r−1)(k−1) layers. Use the same proof with the
remaining number of layers in place of h in the deficit,
keeping the original indices in the scale comparison.
The right side of (1) can still use N=J by monotonicity.
Thus for each fixed 0<ε<1 and r≥2, some q must have at
least floor(εJ/(2(r−1))) distinct suppliers each paying
at least ℓ^((1−ε)J/(r−1)) copies, for large J. In fact
the same argument allows discarding any set of at most
εJ/2 layers, with a loss of at most εJ/2 in the deficit.
This last estimate also holds for any choice of suppliers
among the first-stop trees, provided all layers containing
the discarded payments are removed.

## Layers in decreasing factor order

Use binary logs unless indicated. Fix p and abbreviate h=h_p.
Write a₀ for the binary part of its exponent. Multiply by
the h odd factors l_i in nonincreasing order, giving
a_i=l_i a_(i−1). For the selected-factor version with ℓ^J,
start at a₀=b and multiply J times by ℓ. Put

    A_i=a_i log p,      G_i=A_(i−1),
    F_i=(p^a_i+1)/(p^a_(i−1)+1),      N_i=a_i−a_(i−1).

Assign the full payment from p at the first occurrence of
each prime, as in [LayerRank](LayerRank.md). For i≥1 the
assigned product is F_i/δ_i, where δ_i=1 or l_i. Indeed
an old odd prime can gain just one copy and only if it is
l_i, by lifting. Such a prime already divides p^a₀+1
because its order divides l_i−1 and none of the preceding
factors is smaller than l_i. The order divides 2a₀ and
does not divide a₀, giving the assertion. Any new prime has
order divisible by l_i, so it exceeds l_i and cannot gain
copies in later steps. The binary payment is assigned
initially. In particular log δ_i≤A₀+1.

The [local residue bound](LayerResidues.md#reaching-the-cyclotomic-scale)
applies with γ=1, F=F_i and G=G_i. Its only requirements
on F are F≡1 modulo p and the approximation bounds, which
follow here from

    F_i/p^N_i = (1+p^(−a_i))/(1+p^(−a_(i−1))).

Write m_i for the number of unsplit rows, M_i for the
product leaving S and C_i for the log of the product paid
to S excluding p in this layer. Thus

    G_i ≤ 128 λ^m_i (1+log M_i+log δ_i+C_i).

Over all these layers ∑m_i≤∑log M_i<H+1 since each row
pays a binary factor and omitting the initial layers only
reduces the sum of outgoing costs.

## How long can a recipient cover the scales?

Put Y_i equal to the maximum of 2A₀ and K_pq log q over
recipients q in S excluding p paid in layer i. Each such
recipient has at most m_i+1 suppliers in the layer.
Therefore C_i≤(r−1)(m_i+1)Y_i and log δ_i≤Y_i. Using
m_i≤log M_i and Y_i≥1 gives

    [log(G_i/Y_i)]₊ ≤ m_i log λ + log(128(r+1)(1+log M_i)).

For every q that occurs let j_q be the first index j≥0
with 2A_j≥log q. This exists and j_q≤i whenever q is paid
in layer i. Indeed the total output is below 2F_i, by
abundance, hence log q≤1+A_i≤2A_i. Include a dummy
recipient for 2A₀ with j=0 and K=1.

Assign each i to a recipient attaining Y_i. If its index
is j and its multiplicity bound K, then

    [log(G_i/Y_i)]₊ ≥ (log 3)[i−j−2−log₃ K]₊.

For i≥j+1 this follows from A_(i−1)≥3^(i−j−1)A_j
and Y_i≤2K A_j. For i=j the right side is zero.
If a recipient has t assigned indices, the differences
i−j are distinct nonnegative integers. The sum of the
positive parts on the right, before multiplication by log 3,
is at least

    ∑_{s=0}^{t−1} [s−2−log₃ K]₊
      ≥ [t−3−log₃ K]₊²/2.

The last step integrates the increasing function
[x−2−log₃ K]₊ from 0 to t−1 when t≥1. For t=0
both sides are zero.

By Cauchy–Schwarz and ∑t=h the sum over recipients is
at least [h−3r−∑log₃ K_pq]₊²/(2r). Summing the upper
bounds over layers and applying concavity of log proves
the inequality with this deficit. The argument for a
single p uses only its layers, and for ℓ^J every factor
in the growth comparison is ℓ instead of 3.
