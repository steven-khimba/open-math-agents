# A fixed number of exceptional payments cannot repair a matching

Let n be unitary perfect, a=ν₂(n) and X_p=p^ν_p(n) for each prime
p dividing n. All logs are binary. For every odd recipient q include
the payments

    P_pq = gcd(X_p+1,X_q) > 1,      weight = log P_pq,

also allowing p=2. The product at each recipient q is exactly X_q,
since ∏(X_p+1)=2n. We count a payment as one edge, however many
copies of q it contains.

**Claim.** For fixed C>0 and nonnegative integer h, suppose log n≤Ca.
Take any matching of odd-to-odd payments, meaning at most one chosen
payment per supplier and at most one per recipient. Add any h other
payments, including binary ones if desired. Then uniformly for all
sufficiently large a,

    ∑ weight of uncovered payments ≫_{C,h} a.                         (1)

Equivalently the maximum total covered weight is at most
log n−a−εa for some ε=ε(C,h)>0. This permits unboundedly many
canonical paths. It allows each step to lose factors or gain factors
from other sources. It extends the digit argument in
[FixedPaths](FixedPaths.md) without a geometric input.

There is also a statement with no cap on log n. If the uncovered
weight is o(a), on some subsequence one of the selected chains below
contains arbitrarily many full powers of log size ≥δa for a fixed
δ>0. In particular log n/a must diverge. These full powers need
not be primes.

## A bounded number of chains with errors

Select at most b disjoint ordered lists of odd rows, where b is fixed.
Within each list write the rows as X₀,…,X_{l−1}, from top to head,
in the direction of payment. Length one is permitted. For j<l−1 let

    P_j = gcd(X_j+1,X_{j+1}),        t_j = ν₂(X_j+1),
    α_j = (X_j+1)/(2^t_j P_j),      β_j = X_{j+1}/P_j.

We may even have P_j=1. Use t_{l−1}=ν₂(X_{l−1}+1) and write
C_i for the odd part of X_{l−1}+1 on list i. Let I be the product
of odd payments from the binary row and from the selected rows
to all unselected odd rows. We prove that

    log I + ∑_{lists} ∑_{j<l−1} log(α_j β_j) ≫_{C,b} a.                (2)

Indeed suppose the left side is o(a) on a sequence with a→∞.
The omitted rows have abundance O/I, where O is the product of their
payments back to the selected rows and to 2. Thus O≤2I and log O=o(a).
All binary costs of omitted rows together are o(a). Their entire
abundance has denominator of log size o(a). Apart from payments
between heads and tops, or from the binary row to tops, the remaining
selected-to-selected and binary-to-selected payments outside the
specified links have total log size o(a). They are counted in the
α_j or β_j.

Throughout, pass to subsequences fixing limits of the finitely many
normalised top log heights, head-to-top and binary-to-top payment
logs and total costs per list. The argument only needs that selected
tops have log size O(a), and that for every δ>0 only boundedly many
selected rows have log size ≥δa. Both follow from log n≤Ca. The
first follows even without that cap. Indeed, put

    b_j = ∑_{k<j} t_k,      A_j = ∏_{k<j} α_k/β_k     (0≤j≤l−1).

Telescoping gives

    ∏_{k<j} (1+1/X_k) = 2^b_j A_j X_j/X₀,
    log X_j = log X₀ − b_j + o(a)                                  (3)

uniformly, since the partial abundance is at most two and
|log A_j|≤o(a). Order the selected lists by increasing top log
heights B₁≤⋯≤B_b', with b'≤b. The product of payments into the
suffix i,…,b' from outside it has log at most

    a + ∑_{j<i} B_j + o(a).

Here the earlier heads have odd output at most their top times
2^o(a) by (3), and their internal rows pay only 2^o(a) in side
payments overall. The suffix abundance exceeds one by at least
the reciprocal of this incoming product. It exceeds one by at most
2(a+1)2^(a+1−B_i+o(a)) by (3), since there are at most a+1 odd
rows and the total cost is a+1. Thus B_i≤2a+∑_{j<i} B_j+o(a).
This proves the required O_b(a) bound.

## Weighted binary digits

Write T_i=X₀ for a selected top, s_i=∑_{j<l} t_j. The exact recurrence
X_j=2^t_j (α_j/β_j) X_{j+1}−1 and the final head identity give

    T_i = 2^s_i A_{l−1} C_i − V_i,      V_i = ∑_{0≤j<l} 2^b_j A_j.     (4)

Every A_j is positive, an odd rational unit at 2. The numerators
and denominators of all A_j divide respectively the product of all
α's and the product of all β's. Both products have log size o(a).
In particular these entries have a **common** denominator of log
size o(a), even for lists of growing length.

Assume for contradiction that for every δ>0 the count of selected
rows of log size ≥δa stays bounded. By (3) the limiting sets of
normalised marker positions b_j/a have the same structure as in
[PathAccumulation §1](PathAccumulation.md#1-there-must-be-an-infinite-set-of-limiting-positions).
The only possible accumulation point in a list is the top log
rate, and if attained as an accumulation point it equals the
total cost rate and the head log rate is zero.

Some marker set must be infinite. Otherwise the positive limiting
log rates of selected rows form a finite list. Cut each list just
before the final segment of rows of log size o(a), which exist
as a final segment by (3) and monotonicity of b_j, allowing empty
segments. The abundance of each such segment has denominator
of log size o(a) by telescoping (4) on the segment, since its
first vertex and the common denominator have that bound. Include
the entire omitted abundance with these segments. Their product
is strictly below two, so its distance from two is ≥2^(−o(a)).
The binary row and the bounded number of remaining rows of
positive limiting log rate cannot supply this gap.

## Why the algebraic proof still works

Use the sequence fields K,k,F and the residue field κ of
[FixedPaths §§2–5](FixedPaths.md#2-a-residue-field-and-a-count-of-monomials).
Here k consists of rational sequences of log height o(a) and F
adjoins all powers of two with exponent O(a). The following details
check the changes required by (4).

* Keep only lists of positive top rate. Each discarded list has
  total cost o(a), its top and head have log size o(a), and its
  internal side payments are negligible. At each retained top the
  binary and retained-head payments therefore account for its full
  log rate. Conversely each retained C_i is the product of its
  retained-top payments times a factor in k. The multiplier A_{l−1}
  is also in k.
* Every positive-rate top is reachable from 2 along positive-rate
  binary and head payments. Otherwise the union of unreachable
  lists has external input of log size o(a), so by cancellation
  its total binary cost is o(a). Then all its vertices have log
  size ≫a by (3), contradicting its abundance gap above one, which
  is ≥2^(−o(a)). The column fractions therefore give the same
  contracting matrix as in FixedPaths.
* The narrow-box proof in §2 there concerns payments to distinct
  top primes alone and is unchanged. For the monic reductions
  in §3, if s_i/a has positive limit, the rate-zero terms of V_i
  sum to an element of k by the common denominator bound, and
  the other rates are separated from zero. When s_i=o(a), V_i
  itself belongs to k. The multiplier in (4) is a unit at 2.
  Thus the same free parameters have algebraically independent
  residues.
* In the residue argument of §4, a polynomial of fixed degree in
  the V_i and binary shifts now has polynomially many terms with
  varying coefficients, all of log height o(a) and with a common
  denominator of log size o(a), by the fixed degree. The set of
  limiting positions is unchanged. The proof splitting terms at
  a gap immediately above the scaled valuation uses only these
  coefficient bounds. The free parameters consequently remain
  independent over F(V).
* For Z_i=V_i/2^s_i, group the weighted digits exactly as in
  [PathAccumulation §3](PathAccumulation.md#3-a-variation-of-the-digit-sums).
  The vector at an isolated positive position δ, after scaling
  by 2^floor(δa), still belongs to k by the common denominator
  and uniform height bounds, and is nonzero and nonnegative by
  positivity. The remainder supported at rates tending to zero
  has log height o(a) by the same denominator bound. In the proof
  isolating a unique sum of positions for a polynomial of degree h,
  the coefficient denominators again divide the h-th power of the
  common denominator times the fixed coefficient denominator.
  These are the only required changes. We obtain a derivation
  fixing F and the free parameters, with ∂V_i≥0 for every retained
  list and ∂V_i>0 for at least one.
* Finally on each row with a positive-rate payment to another
  retained top the head has positive log rate. All its list
  vertices then have log size ≫a by (3). Since (4) gives
  1+V_i/T_i equal to the list abundance, V_i/T_i→0 there.
  This is the contraction condition in §5 of FixedPaths.
  Differentiation therefore makes the logarithmic derivative
  of the binary product strictly negative although it is fixed.

This contradiction proves (2), and also the assertion about many
large rows without the size cap.

## Passing from a matching to lists

Suppose the uncovered weight in (1) is o(a). The directed matching
on odd rows consists of paths, isolated vertices and cycles. Mark
all odd endpoints of the at most h extra payments. Retain every
component containing a mark. At each marked vertex cut its incoming
and outgoing matching edges when present. This leaves disjoint
ordered lists, including marked singleton rows, with all cycles
opened. Their number is bounded in terms of h alone, for example
by 6h. Every covered odd payment either stays within an omitted
component or goes between selected rows, or from 2 to a selected
row. Thus log I=o(a).

Each matching edge cut between selected rows now goes from the
head of one list to the top of another. Each extra covered edge
has a marked singleton recipient and either a marked singleton
supplier or the binary row. Thus all α_j and β_j come entirely
from uncovered payments, each counted at most twice. This
contradicts (2). For h=0 all binary payments are uncovered and
already have weight greater than a.

Equivalently, in any limiting picture with log n=O(a) and no
weight escaping to edges of vanishing individual rate, infinitely
many positive-rate edges must be removed to leave a matching.
Indeed if deleting finitely many suffices, the remaining positive
edges have disjoint supplier and recipient roles, so a finite
initial collection of them and the deleted edges could cover all
but an arbitrarily small proportion of a, contrary to (1). When
counting deletions, binary edges must all be removed.

## Radical consequence with an extra input

Assume the [rational abc bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L56-L59)
used in [ArtinForest](ArtinForest.md#inputs-and-provenance).
Only the qualitative fixed-exponent inequality is needed here,
and its external proof has not been rebuilt for this note.
Then in (1) and (2) one may replace log n≤Ca by log rad(n)≤Ca.

Indeed suppose (2) fails under this weaker cap. For each nonterminal
X_j=p_j^e_j with X_{j+1}=p_{j+1}^e_{j+1}, apply abc to X_j+1.
Since P_j is a power of p_{j+1} or one, this gives

    log X_j ≤ 2(1 + log p_j + log p_{j+1} + log α_j) + O(1).

Summing over the disjoint lists uses each prime at most twice.
The number of odd rows is at most a+1, the sum of log α_j is o(a)
and the finitely many terminal heights are O_b(a) by (3) and the
suffix cut. Thus the sum of all selected heights is O_{C,b}(a).
The required bounded counts at every fixed positive scale follow,
giving precisely the same contradiction as before.

[Finite controls](check_infinite_flows.py) test (3), (4) and the
common denominator on ordered lists of up to four odd rows from
the five known examples. [Output](infinite_flows.log).
