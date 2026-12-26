# A two-round argument with rational abc alone

This separate route uses the rational abc statement imported
by [HighCutABC](HighCutABC.lean), in its general three-integer
form. It does not need the higher-dimensional conjectural input
of [ShiftedTorus](ShiftedTorus.md). The existing Lean file checks
a specialisation for another argument, not this proof.

Fix an odd prime r. Suppose q=m r^h−1 divides r^d+1, with
m≥2, r∤m, H=h log r→∞, V=log m=o(H). Then

    H² ≤ (1/2+o(1)) d log r · V.                                (1)

Suppose ρ=d(log r)V/H² tends to a limit R<2.
Write d=ih+j with 0≤j<h, taking j/h→θ on a subsequence.
The [floor inequality](SelfProfile.md) gives R≥1.
Set K=(m^i+r^j)/q, a positive integer with
log K=(R−1+o(1))H. We have

    m^i + (K+r^j) = K m r^h.

For any positive a+b=c with log c=O(H), abc gives

    log c ≤ log rad(ac) + log b + o(H).

Indeed divide by gcd(a,c), use rad(b/gcd(a,c))≤b/gcd(a,c),
and let the abc error tend to zero after H grows. Apply this
estimate with the parenthesised term in the role of b.
The joint radical of the other terms costs at most
log K+log m+log r. Hence

    R ≤ R−1+max(R−1,θ).

This forces θ=1. Now ℓ=h−j=o(h), and
K′=(m^(i+1) r^ℓ+1)/q is a positive integer since
m^(i+1) r^ℓ ≡ r^(−d) ≡ −1 modulo q. Again
log K′=(R−1+o(1))H. Apply the same estimate to

    m^(i+1) r^ℓ + (K′+1) = K′ m r^h.

We obtain R≤2(R−1), a contradiction.

## Consequence for even b at 3

In [TwoGeneration](TwoGeneration.md) with β=0 one may conclude

    Δ ≥ (2√2−√2 B₀−o(1)) S,

where B₀=(3−2√2)/4 from [OrbitSavings](OrbitSavings.md).
Under its polynomial order hypothesis one may take B₀=0.
For detail, fix a<√2 with a>1 and put u′=aH/S.
At v=log m/log b≤9 and H≥εS for fixed ε>0, (1) at
the half-order gives v≥(b/d)(u′)² eventually. The contribution
of H<εS to positive savings (cu′−v)₊ for 0<c<1 is
O(ε²)+o(1) after weighting by λ: discard d<b^(.9)
as before, and use spacing since then v≤aε. For v>9
the original floor bound gives v≥u², and 9>4a², so v≥2a u.

The period calculation now gives λ Σ(cu′−v)₊≤B₀/a+o(1):
the long-period range is still O(S), and the short-period
Riemann sums have step a times the old step, leaving the same
reflection bound divided by a. The discarded g>G tail remains
O_c(1/G²), and we send ε to zero. At 1≤v≤9 the price v+1
is at least 2u′ for H≥εS, and trivially for smaller H.
At v<1 it is 2v. Therefore Δ/S≥2ac−2B₀/a−o(1).
Letting c→1 and a→√2 yields the claimed
**2√2−√2 B₀**. The square-root scale itself is excluded
only in the separate Vojta argument.
