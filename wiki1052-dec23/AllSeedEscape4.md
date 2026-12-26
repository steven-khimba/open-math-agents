# A simultaneous loss at every seed, including arbitrary extra copies

**Conditional draft.** Use the proposed [fixed-power strip](Mixed4.md),
[FractionAll](FractionAll.md) and [SaturatedPaths](SaturatedPaths.md)
with its truncated Vojta input. These arguments and their external
inputs have not been independently verified. All logs are binary.

Take any unitary perfect n with a=ν₂(n) positive. Let S consist of
the odd primes dividing 2^a+1. For p in S put

    H_p=log X_p=e_p log p,      X_p=p^ν_p(n),
    d_p=ord_p(2)/2,             l_p=ν_p(2^d_p+1) log p,
    w_p=min(1,l_p/d_p).

Fix k≥1. At every p select up to k odd recipients, using entire
payments ν_q(X_p+1) log q. Denote the sum of those selected by A_p
and the sum of all the unselected odd payments by M_p. Give each
distinct chosen q an actual tree of at most k rows as in
[SharedForest](SharedForest.md), starting at the full power X_q.
The tree cost B_q is the sum of logs of omitted odd outputs and of
all inputs other than the parent payment at nonroots. Charge no
input at the root. Put B=Σ_q B_q, once per distinct root. Singleton
trees are always available, possibly at high cost.

**Claim.** For each ε in (0,1) there are E and C depending only on
k,ε such that, writing

    U_p=(1−ε)H_p if e_p≥E,     U_p=w_p H_p−ε l_p if e_p<E,

we have

    Σ_{p∈S} [ U_p − M_p ]₊ ≤ C(1+B).                      (1)

There is no bound on n, any exponent, the number of suppliers of a
recipient or its height relative to its supplier. No smallness of B
is assumed. The use of d_p rather than a means a seed can matter
even when H_p/a vanishes. The use of l_p avoids charging the copies
arising from lifting the exponent a/d_p to the polynomial at d_p.

For B=o(a) the original square loss Σ L_p²/d_p−o(a) follows, with
L_p=ν_p(2^a+1) log p. Indeed H_p≥l_p, Σ l_p≤a+o(1), and l_p≤d_p+1.
Replacing the square by l_p min(1,l_p/d_p) loses O(1) per seed.
There are o(a) seeds by distinctness. The lifting correction has
Σ(L_p−l_p)≤log a, so the total square correction is O(log² a).
Use (1) with these smaller weights before sending ε to zero.

## Local estimate

For each η>0 there exist E,H₀ and ρ>0 such that, if H_p≥H₀
and each chosen root satisfies B_q≤ρ log X_q, then

    A_p/H_p ≤ η                                 if e_p≥E,
    A_p/H_p ≤ 1−w_p+η                           in all cases.       (2)

The first bound applies even to odd suppliers outside S.

First there are constants E₀,H₁ and ρ₀>0 such that a root of height
h≥H₁ with B_q≤ρ₀ h has exponent below E₀. Otherwise pass to roots
with h→∞, e_q→∞ and B_q=o(h). Cancellation gives

    h ≤ B_q + Σ_{v in tree} ν₂(X_v+1).

Choose a path to a row paying at least h/(2k) binary units.
At every step X_next divides I_next (X_current+1) with
log I_next≤B_q, so all heights are O(h). SaturatedPaths with
small prime set {2} contradicts the marked payment. Increasing E₀
covers h<H₁ too. This is the sequence argument of SharedForest.

Now suppose the first inequality in (2) fails along a sequence with
e_p tending to infinity and all relative tree costs tending to zero.
One selected payment has size at least η H_p/k, so its root height
is comparable to H_p, since e_q<E₀ and q divides X_p+1. As before
some row of that tree pays a positive fraction of H_p to 2. Start
the path at p itself. The first step X_q divides (X_p+1)^E₀
even with arbitrary other inputs at q. Subsequent steps have
negligible missing inputs. SaturatedPaths again contradicts the
binary payment. This proves the first assertion by uniformity.

For the other assertion it remains to consider a fixed exponent
e_p=e after extraction. A violation forces p→∞ and w_p bounded
away from zero since A_p≤H_p+1. Thus d_p→∞ and log p is comparable
with d_p because l_p≤e log p. The line inequality on 2^d_p+1 gives

    log((2^d_p+1)/rad(2^d_p+1))=o(d_p),

so l_p=log p eventually. Pass to log p/d_p→z>0. All root heights
are O(d_p) by the root exponent bound. The numerical tree used
in Mixed4 has X_q at its root and the entering parent payment at
each other vertex. The omitted inputs and outputs give exactly
the small coefficients required by that argument. Use Z=p,
scale d_p, and power e in Mixed4 (FractionAll for e=1).
Then A_p≤e d_p z(1−z)+o(d_p), as required.

## Summation

Use (2) first at η=ε/2 and keep that E. Use its second inequality
again at η=ε/(2E), decreasing ρ and increasing H₀ as needed.
Delete every chosen incidence with B_q>ρ log X_q. Across all
suppliers these deleted payments total at most B/ρ since the
incoming product at q is X_q. For the remaining choices,

    M_p ≥ H_p−2−A_p,

since p is a seed and pays at most two binary units. At e_p≥E
the allowance εH_p/2 absorbs the two units once H_p≥4/ε.
At e_p<E, use H_p≤E l_p and absorb the units when l_p≥4/ε.
All exceptional seeds have bounded H_p, hence bounded number and
total cost depending only on k,ε. Restoring deleted payments
increases the sum of positive parts by at most B/ρ. This proves (1).

In particular, when B=o(a), a set of seeds with minimum exponent
tending to infinity can place only o(a+Σ H_p) selected bits,
with the sum over that set. This last assertion needs only
SaturatedPaths. Large omitted factors, many small recipients and
trees of increasing complexity remain genuine possibilities.
