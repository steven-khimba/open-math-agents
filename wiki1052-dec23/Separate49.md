# Distinct orders on one path without any bound on active heads

This is a proposed extension under the arithmetic and geometric
assumptions of [Scales47](Scales47.md), including the written
suffix and polynomial comparison arguments there. It does not
use the assumption that b or τ(u) is bounded.

Fix c>0. For a=ν₂(n) and p dividing Y=2^a+1 put d_p=ord_p(2)/2.
Give p the label d_p, refined when d_p=2m with m odd by including
the sign s for which p divides F_s(m) of [Signs47](Signs47.md).
For all sufficiently large d_p, mark p if log₂ p≥c d_p.

**Different marked labels must occur on different active paths.**
The threshold depends on c. Thus b is at least the number of
distinct marked labels. The assertion says nothing directly about
levels consisting entirely of smaller prime factors.

## Localising the argument

For large d_p the prime cannot be on an inactive path by Mass39
applied to d_p and Core39. The bounded suffix argument of Scales47
starts at a single such prime and uses only c, independently of
the other paths. Two marked primes on one path have comparable
d by their common terminal size. Take a countersequence and the
notation in Scales47 with p earlier and q later, scale H=d_q.
The repeated-position proof there is local. For the simple terminal
argument we replace both uses of the global divisor bound as follows.

## Separating the boundary with two binary factors

We need an element C of K=k(U) divisible by q and a unit at p.
Write Y_j=2^j+1. If d_p does not divide d_q, take C=Y_(d_q).
If d_p properly divides d_q, choose any prime r dividing d_q/d_p.
It is odd. Take

    C=Y_(d_q)/Y_(d_q/r).

The denominator is divisible by p and the quotient reduces to
r modulo p by the alternating geometric sum. Since r≤H and p
grows exponentially, this is a unit. The denominator is prime
to q by exact order. For equal indices but opposite signs take
C=F_s(m) on q's side. These are all expressions in a bounded
number of dyadic powers of log O(H) regardless of τ(u).

Now use the zero-cost exposure in
[Scales47](Scales47.md#adjoining-the-terminal-at-zero-extra-cost).
In fact the same exposure works also for a repeated q at different
labels. This gives algebraicity, then the polynomial shapes and
D_p=D_q=1 by the small-constant argument there.

## Replacing the bounded odd part of t

Refine each one-variable subdivision N to a multiple of four
before factoring. Then the exceptional second shape occurs
exactly when ν₂(d)=1, since m in the polynomial classification
is odd and b there is d mod N. Hence both endpoints have the
same type. For the second shape the degree comparisons in
Scales47 use no further divisor bound.

For ordinary shapes the exponent t is integral and ν₂(t)=ν₂(a).
If q is binomial, t is a growing power of two by primality, so
the binomial proof still applies. Suppose m_q≥2 and e₁=1.
Use equation (5) there and λ=lim t/H. If m_q≥4 then γ(x₁)≥3λ
since k₁≤t+O(1). The linear comparison (6) holds. At quadratic
order both ordinary log coefficients have magnitude 1/2, so
E₀²=E₀ and E₀=1. It follows that t_p=t and k₁=(m_q−m_p)t
by leading terms. This is impossible since the next smaller
possible degree is at least two less.

For m_q=2 we have q=Φ₆(2^t)=1−2^t+2^(2t).
Every odd prime dividing t is 3 by primality and cyclotomic
factorisation. If k₁ grew unboundedly, every fixed odd prime r
with 2 primitive modulo r would divide q−1, as in Scales47.
Then r−1 divides t, so all these r−1 are supported on {2,3}.
There are only O((log X)²) such integers up to X, contradicting
the Artin density input. Thus k₁ is bounded and may be fixed.

Here γ(x₁)=2λ and ν₂(x₁−1)=t−k₁. If present, k₂≤t+O(1)
by lifting, so γ(x₂)≥3λ. All subsequent corrections are smaller
than quadratic. The first correction in (5) has coefficient
2^k₁−1 at 2^(−2t), multiplied by E₀ since e₁=1. The quadratic
coefficient of ln(1−W+W²) is 1/2. Using (6) again and writing
B_p=±1/2 for the quadratic log coefficient at p gives

    B_p E₀² = E₀ (1/2 + 2^k₁ − 1).

Thus E₀=2^(k₁+1)−1, an odd integer greater than one. This is
impossible since E₀ is one or a product of positive even
exponents. This finishes the local replacement.

## Consequence for unmarked levels

Fix δ>0. For a growing level d with φ(2d)≥δd, each label
has at least δd/2−o(d) bits at exact order on active paths,
counting each prime once, by Signs47, Mass39 and abc on Y_d.
If the label is unmarked, every contributing path has at most
O(cd+1) bits there. Indeed start at its first contributing prime
and sum the base logs of the suffix as in Scales47. Hence for
all sufficiently large d the label either has its own marked
path or occupies ≫ δ/c distinct active paths. These latter sets
may overlap across levels. No uniformity as c tends to zero
is asserted for the threshold.

One can sum the unmarked alternative **within a band**. Let R
be the number of unmarked labels satisfying D≤d<2D and the same
totient constraint. On a given path start at the first prime of
any of these R labels. Its log is at most 2cD. The same suffix
bound now covers every remaining contribution to their union.
The supports are disjoint, so R ≪ c b/δ for sufficiently large D.
Thus for any fixed ε>0 one can choose c sufficiently small that
in every sufficiently large band at most ε b such labels lack
a marked path. The marked paths are distinct even across bands.
In particular for J such bands with disjoint levels the total
number of eligible labels in them is at most (1+Jε)b. The
dependence of the threshold on ε prevents summing an unbounded
number of bands with a fixed total error.
