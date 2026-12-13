# A second square-class condition at the binary place

Use the hypotheses and extracted sequence of the
[square-source scale argument](erdos1052-h2-square-scales-2026-12-13.md).
Write X=p^(2^h), h≥1, H=log₂ X, and λ_i=lim t_i/H. Rescale each
2^t_i by s^λ_i in the tree recurrence and call the source value F(s).
The source multiplier itself stays fixed. Thus F(1)=X. Its constant
term C=F(0) is obtained by replacing the first positive-rate vertex
on each branch by −1 and ignoring all descendants of that vertex.

**The rational square class of C escapes every finite set.** In
particular some unbounded cost is of rate zero and has no strictly
positive-rate ancestor. As all residuals are bounded, otherwise the
truncated recurrence would have only finitely many constant terms.
This conclusion concerns the costs before the first positive rate,
whereas the real-place result concerns the product at the slow boundary.

## Proof

C is a 2-adic unit since the original source and all retained rows
have even multipliers, and all packet denominators are odd. Its
rational numerator and denominator have log size o(H), since all
remaining rates are zero. Expand the finite expression F(s) as a
sum of terms c 2^u s^β where the rational c has bounded height and
u/H tends to β. There is a fixed δ>0 such that every nonconstant
term has rate at least 2δ. Thus E=(X−C)/C has v₂(E) ≥ δH eventually.

If C has fixed square class on a subsequence, write C=d B² with d
a fixed signed odd squarefree integer and B rational of log height
o(H). Here B is a 2-adic unit. Since X is an odd square and E tends
to zero 2-adically, d is a square in ℚ₂. Choose an algebraic root
α of d there. By passing to a subsequence and changing its sign if
necessary,

    √X = α B Σ_{j≥0} binom(1/2,j) E^j     in ℚ₂,

where √X denotes the positive integer. The j-th binomial coefficient
has valuation at least −2j by its factorial formula. Fix J with
(J+1)δ>2. Truncation after J gives an error of valuation above H
eventually, by the geometric bound on the omitted terms.

Expand using E=(F(1)−C)/C, group by rate and discard rates above
1/2. There are finitely many terms, so the discarded terms have
valuation at least (1/2+ε)H for some ε>0. After extraction, the
remaining nonzero rational groups Z_β satisfy

    v₂(√X − α Σ Z_β) ≥ (1/2+ε)H,    0 ≤ β ≤ 1/2,
    Z_β = 2^floor(βH) times a rational of log height o(H).

Indeed within a group binary exponents differ by o(H) and there
are boundedly many coefficients of log height o(H). The zero-rate
group is Z₀=B, and all positive-rate groups tend to zero 2-adically.

If d≠1 apply the [two-place Subspace Theorem](https://www.numdam.org/item/CM_1992__82_3_245_0.pdf)
to the coordinates √X and Z_β after clearing denominators of log
size o(H). Use coordinate forms at infinity. At two replace the
first coordinate by the approximation form and keep the others.
Each cleared Z coordinate contributes at most 2^o(H) across the
two places. The first pair contributes at most
2^(H/2+o(H)) 2^(-(1/2+ε)H). The vector height is at most
2^(H/2+o(H)), and removing a common integer divisor cannot increase
the product. Thus a fixed nontrivial rational relation holds on a
subsequence. Divide by B and take the 2-adic limit. The coefficients
of √X and Z₀ must vanish since α is irrational. Distinct real growth
rates of the other nonzero groups then forbid the relation.

For d=1 the approximation is exact eventually. Indeed after clearing
denominators its integer error has magnitude at most 2^(H/2+o(H))
and is divisible by a power of two larger than this. Squaring gives

    F(s) = (Σ Z_β s^β)²

first at s=1 and then at every positive s: after subtraction each
nonzero group of rate γ has magnitude 2^(γH+o(H)), so the largest
nonzero rate cannot cancel even if lower groups have opposite signs.
This contradicts the sign change in the linked proof: as s decreases
from one, the first zero must occur at the source, with positive
derivative. This completes the second square-class obstruction.

## The smallest possible forest

If m=h+3, the h+1 positive costs, one fast direct child q with
cost one and one slower unbounded simple vertex v exhaust all
vertices. Every direct child has cost one. The slow vertex cannot
have a positive-rate descendant, so it is a leaf. It cannot itself
be a direct child because then its cost and residual are bounded.
Its cost tends to infinity. By the result above it cannot lie below
any positive-rate vertex. Hence **v must be a child of q**.

For h=1 with all packets full and all odd residuals one, put
M_j=2^j−1. The only possible unbounded shapes after extraction are

    p² = 2q−1,   q = 2 M_b M_a M_c − 1,
    p² = 2q−1,   q = 2 M_b (2^a M_c − 1) − 1.

Here b→∞ with b=o(H), while a and c have positive rates.
Each displayed M is a full prime power. In fact it is prime:
if 2^j−1=r^f with f even and j≥3 the residues modulo 8 disagree.
For odd f>1, the odd quotient (r^f+1)/(r+1)>1 cannot divide 2^j.
In particular b and c are prime, and a is prime in the first shape.
These are necessary shapes only. The argument does not rule out
either one or remove the hypotheses on forest size and residuals.

The script experiments/h2_square_constant.py checks truncation at
the first positive rate and the binary error estimates on 4,129
synthetic trees, and enumerates the two minimal shapes up to sibling
order after the necessary vertex positions are imposed.
