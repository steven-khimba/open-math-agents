# Odd exponent divisors force expansion through arbitrary descendant forests

Let X=p^e with p>1 odd, e≥3 odd. The base need not be prime:
one may take **any odd divisor e≥3 of the actual exponent** and
absorb the complementary power into p. Put C(y)=(y^e+1)/(y+1)
as a polynomial. Split X+1 into p+1 and C(p).

Choose two finite forests A,B of odd powers x_i>1, fed respectively
by p+1 and C(p). Each vertex receives a divisor x_i/I_i from its
parent. Write the exact equations

    p+1 = 2^t U ∏_{roots A} (x_i/I_i),
    C(p) = V ∏_{roots B} (x_i/I_i),
    x_i+1 = 2^t_i O_i ∏_{children j} (x_j/I_j),

where U,V,O_i are odd positive integers. Partial supplies and arbitrary
stopping are allowed: unselected odd factors stay in U,V,O_i. In an
actual unitary perfect number, follow full uniquely supplied powers
or choose one parent for a split recipient, avoiding cycles. If the
two initial factors share a prime, choose copies from just one side
for its parent and leave the other copies in the residual.

With binary logs let m be the number of vertices, n=m+1,
I=∏ I_i, D=UV∏ O_i and K=n+log(DI). Then

    log X ≤ log D + n n! e^(n−1) h,    h ≤ 4eK,                 (1)
    log^[5] X = O(K).                                         (2)

The first bound is elementary. The second uses the effective radical
estimate as in the [one-generation argument](erdos1052-h2-repeated-rank-2026-12-13.md),
with iterates clipped below at one. Neither estimate charges the
binary costs inside the chosen forests, even at the initial row.
In particular, arbitrarily long binary costs cannot be hidden on
a bounded number of descendants with bounded residuals.

## Proof of (1)

Define F_i = Z_i O_i ∏_{children j}(F_j/I_j) − 1 recursively,
Y = Z₀ U ∏_{roots A}(F_i/I_i) − 1, and
G = V ∏_{roots B}(F_i/I_i). Evaluate Z₀ at 2^t and the remaining
variables at 2^t_i. Then P = I^e (C(Y)−G) vanishes. It is integral:
in each forest expansion every denominator occurs at most once
per monomial before taking powers. The coefficient norms of Y,G
are each at most 2^n D by induction, using 1+u ≤ 2u for the
upper estimates u≥1. Thus h=floor(log ||P||₁) ≤ 4eK once we
know P is nonzero.

Suppose P remains zero under rescaling every evaluated variable by
s^z_i, for all real s>0. Since C is strictly positive on the real
line, G stays positive. All vertices in B must stay positive: at
the first zero along a segment from 1, either G vanishes or a
parent has already become −1. For each vertex, F_i+1 is bounded
above by the fully expanded expression omitting all subtractions
in its subtree. This is a positive constant times s to the sum of
the z's in that subtree. Since it exceeds one for every s>0, the
sum is zero. Subtract child sums to see that all B coordinates
are fixed. Hence C(Y) is constant, and so is Y by continuity since
C is nonconstant. The identical positivity argument now applies
to A using Y+1=p+1>0, after which Z₀ is fixed too.

Thus no nonzero direction works. Sorting monomials by specialised
binary exponent, split at gaps above h. The lower sum at each split
vanishes by divisibility and the norm bound. Consecutive exponent
vector differences within blocks have full rank, since any common
orthogonal direction would preserve the zero blocks by rescaling.
The entries have magnitude at most e and dot products with the cost
vector at most h in magnitude. Cramer's rule gives the displayed
bound on each cost, n! e^(n−1) h. Multiplying the forest equations
gives X < 2^(t+Σt_i) D/I, proving (1).

## Large exponents need only B

Write b=|B|, J=V ∏_{i in B} O_i I_i and H=log X. For
e≥8·2^b we show

    H ≤ O(2^b (Z+b+1+log J)),                                (3)

with no restriction on A, U or t. Here η=1/(8·2^b) and Z is the
natural log threshold of the
[effective radical estimate](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Statement.lean),
namely Z=2^(d³), d=2^(s^50), s=2^ceil(64000/η).

Sort the b values z_j=min(H,log x_j) increasingly. At each z_j,
start at the roots of B and retain vertices with log x_i ≥ z_j
only while every ancestor also qualifies. Let E be those retained
and F their first excluded children, including excluded roots.
This works even when partial supply makes a child larger than its
parent. Take the reduced ratio

    M/N = (1+1/X) ∏_{i in E}(1+1/x_i).

The radical of MN divides 2p(p+1) J ∏_{i in F} x_i by cancellation
of every retained x_i against its parent packet, leaving I_i in
the denominator. Also

    0 < (M−N)/M ≤ (b+1) 2^(−z_j).

Write I_B=∏_{i in B} I_i. After cancellation every retained packet
denominator divides I_B and the starting denominator is X. Hence
N ≤ X I_B, so directly log M ≤ H+log J+b+1 by M/N ≤ 2^(b+1).
This latter estimate suffices alone.

If ln M < Z then z_j ≤ 2Z+log(b+1) by integrality. Otherwise
apply the radical estimate to N+(M−N)=M. Using the radical bound
above, log(p+1) ≤ 1+H/e and log(M−N) ≤ log M+log(b+1)−z_j gives

    z_j ≤ 2Z + 5(b+1+log J) + (2/e+η)H + Σ_{i<j} z_i.

Finally H ≤ 1+H/e+log J+Σ z_i by the initial C(p) equation
(or trivially if a value was capped). Summing the recurrence costs
a multiplier 2^b−1. Since 1/e + (2^b−1)(2/e+η) ≤ 1/2 we obtain
(3). Taking five iterated logs of X gives (2) in this range. For
e<8·2^b, (1) gives log^[2] X=O(K²), also sufficient.

In particular, for a sequence with unbounded odd exponent divisor
and bounded B size, log J must be comparable from below to log X.
This forces a large residual or incoming deficit even if the entire
p+1 forest is unrestricted. It leaves large B and powers of two
as exponents outside this conclusion, and does not settle H2.

The exact checks in experiments/h2_forest_rank.py cover 80 synthetic
forests including 37 with nested edges and 40 with partial supplies.
They test polynomial integrality, rank, cancellation and rational
cut bounds, not the external radical input or unitary perfection.
