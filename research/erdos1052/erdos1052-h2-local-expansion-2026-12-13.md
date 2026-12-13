# Effective expansion near a large exponent

This gives a local restriction for unrestricted support and makes the
[fixed quotient result](erdos1052-h2-fixed-quotient-2026-12-13.md)
effective. All logs are natural. The arithmetic input is the
[effective radical theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Main.lean)
with its [threshold](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Statement.lean).
The argument here is on paper.

Write X_r = r^e_r for the full power at each prime of a unitary
perfect number n. Draw arrows r → q for odd primes q dividing X_r+1.
By ∏(X_r+1) = 2n, the incoming multiplicity at each odd q is e_q.

Fix an integer k ≥ 0. Put

    F = 4·2^k,  δ = 1/F,  D = k! F^k,  N = (k+1)D,  η = δ/(8D),
    s = 2^ceil(64000/η),  d = 2^(s^50),  Z = 2^(d^3),
    H₀ = 8 F (Z + log N + 2).

Choose a source p maximising X_p among rows with e_p ≥ F, if any.
One may restrict this choice to odd rows alone. Put H = log X_p.
If H ≥ H₀, form the set of distinct odd primes other than p
reachable in at most k+1 arrows from p. **Even after deleting its
k largest elements, the remaining product is at least X_p^(1/F).**
No bound on the number of neighbours or other primes is assumed.

## Cancelling a prefix of recipients

Order the reachable set as q₁ > q₂ > …, padding by ones as needed.
Let R_j = 2p ∏_{i>j} q_i. For 0 ≤ j ≤ k let z₀ = H and
z_j = min(H, log q_j) for j ≥ 1. We show

    log R_j ≥ z_j − δH.                                       (1)

If z_j ≤ δH this holds at once. Otherwise each selected q_i, i ≤ j,
has exponent below F by maximality of X_p. Among those selected keep
only the primes reachable from p by paths using just selected primes
after the initial vertex. Call this set J. Every successor of a row
in J or of p has all its prime factors in J or dividing R_j:
a shortest selected path uses at most j arrows, and one further
arrow is allowed. A selected but unreachable prime cannot be an
immediate successor of the retained set.

Write X_p+1 = C ∏_{i∈J} q_i^c_i and
X_{q_i}+1 = D_i ∏_{l∈J} q_l^a_il with all selected factors removed.
For M = diag(e_{q_i}) − (a_il), the argument in the linked fixed
quotient note gives M invertible with nonnegative inverse. In fact
M applied to the vector of log q_i is strictly positive because
each D_i ≥ 2. Set L = |det M| and h = L c M^(-1), using L=1 and
empty h for empty J. The determinant expansion gives 1 ≤ L ≤ D
since all entries have magnitude at most F. Also h is integral
and 0 ≤ h_i ≤ L. Indeed the column capacities give c ≤ 1ᵀ M
coordinatewise, and multiplication by M^(-1) preserves order.

Put A = X_p^L and B = C^L ∏ D_i^h_i. Then rad(AB) divides R_j
and

    B/A = (1+1/X_p)^L ∏ (1+1/X_{q_i})^h_i,
    0 < (B−A)/B ≤ log(B/A) ≤ N exp(−z_j) ≤ 1.

Let g = gcd(A,B), b = B/g. Since (B−A)/g ≥ 1, we have
log b ≥ z_j−log N ≥ Z, and also log b ≤ DH+1 ≤ 2DH.
Apply the effective radical theorem to A/g + (B−A)/g = b.
Its radical divides R_j times (B−A)/g. Consequently

    (1−η)log b < log R_j + log b + log N − z_j.

Since η log b ≤ δH/4 and log N ≤ δH/8, this implies (1).

## Removing the largest primes

At j=0, (1) gives log R₀ ≥ (1−δ)H. Inductively

    log R_j ≥ (2^(−j)−δ) H.

If log q_j ≥ H use (1) directly. Otherwise log R_{j−1} =
log R_j + log q_j ≤ 2 log R_j + δH by (1). This proves the
induction, including padding. At j=k the lower bound is 3δH.
Subtract log(2p) ≤ log 2 + δH ≤ 2δH to get the assertion.

## Explicit consequence for the seed quotient

For a = v₂(n) positive, put u = n/(2^a(2^a+1)). Every arrow from
an odd row terminates at a prime of u, because u is the product
of the odd parts of the odd successors. If ω(u) ≤ k, choose p among
odd rows. Expansion is impossible. Thus every odd exponent is at
most E = F + ceil(H₀/log 3). The number of odd rows is at most
2kE+1: at most kE rows can supply an odd prime, since Ω(u) ≤ kE.
Among the remaining rows X_r+1 is a power of two. At most k of
them have base dividing u. A base outside u divides 2^a+1 and
cannot be 7 modulo 8, so only X_r = 3 is possible there. Hence
there are at most m = 2kE+2 rows including 2. The elementary
[prefix bound](erdos1052-h2-three-quotient-2026-12-13.md) gives
n ≤ (2m)^(2^m−1). These constants are symbolic, far too large to
use for direct enumeration.

## Checks and limitations

Run `python3 -B experiments/h2_local_expansion.py` from the checkout.
The 154 checks on the five known examples test neighbourhood
selection, capacities, exact matrix cancellation, endpoint prime
cover and abundance ratio. Six have determinant magnitude above 1.
They do not reach the effective threshold or prove the general theorem.

The local theorem allows a family with an increasing number of
recipients. Even if one large power has many neighbours it gives
no contradiction when their collective logarithmic mass is large.
