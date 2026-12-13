# A joint rank constraint for arbitrary seed branching

Use the [seed assignment](erdos1052-h2-seed-forks-2026-12-13.md).
All logarithms are base two. Let q₁,…,q_m be the nonseed odd primes
assigned to seed rows, t_i their dyadic costs, and D_i=(q_i+1)/2^t_i.
Suppose m>0. The assignment is arbitrary and the number of children
per row is unrestricted.

There are m linearly independent vectors v in {−1,0,1}^m with

    |v · t| ≤ h ≤ 6R,       R = 1+|T|+log W+Σ_{q in T} log D_q.

Here T denotes all odd nonseed primes and W = n/(2^a (2^a+1) ∏_{q in T} q).
The sharper h is defined below. In particular for every nonzero
integer vector z and real d>0,

    d ≤ h + Σ |t_i − d z_i|.                                (1)

Even if l<m costs are discarded, a common divisor d of the remaining
costs satisfies

    d ≤ (l+1) l^(l/2) h,                                   (2)

with factor 1 when l=0. Thus a few arbitrary exceptions cannot rescue
a common step much larger than the total size of the coefficients.
These are written necessary conditions, not a proof of finiteness.

## Exact polynomial

For each seed base r let J_r be the indices assigned to it.
Write X_r+1=U_r ∏_{i in J_r} q_i, where X_r is the full power in n.
The integer U_r is even. Set V=(∏_r X_r)/(2^a+1), which divides W.
Put c=a−Σ t_i ≥ 0, since at least one cost is paid by a seed row
and the sum of all odd costs is a+1. Define

    P(Z) = ∏_r (U_r ∏_{i in J_r}(D_i Z_i−1) − 1)
           − V (2^c ∏_i Z_i + 1).

Thus P(2^t₁,…,2^t_m)=0. The disjoint assignment makes P multiaffine.

For any nonzero real vector z, the function P(2^t_i x^z_i : i≤m)
cannot vanish identically on x>0. Indeed choose a changed coordinate i
and take x where D_i 2^t_i x^z_i = 1. Its seed factor now equals −1,
whereas at x=1 it equals X_r>0. At an intermediate point the factor
vanishes, but the subtracted term is strictly positive. This also shows
P is nonzero even after collecting equal monomials.

Let h be the floor of log of the sum of absolute coefficients of P.
The norm is bounded by

    ∏_r (1+U_r ∏_{i in J_r}(1+D_i)) + V(2^c+1).

There are at most R seed rows. Their total cost C is at most 2R.
The odd parts of the U_r multiply to a divisor of W, so Σ log U_r
≤ C+log W. Also Σ log(1+D_i) ≤ |T|+Σ log D_q. The first summand
has log at most 4R. For the second, c≤3R by the nonseed accounting
in the linked note, so its log is at most 4R+1. This gives h≤6R.

## Carries and rank

Sort the nonzero monomials by exponent s = v·t, where v is the
zero-one vector indexing a monomial. Across any adjacent gap greater
than h the lower partial sum is divisible by 2 to the next exponent
because the complete sum is zero. Its absolute value is strictly
smaller than this modulus by the coefficient norm. Hence it vanishes.
Split at all such gaps, so each block sums to zero.

Take differences of consecutive zero-one vectors within blocks.
If these did not span, a nonzero real vector z orthogonal to them
would assign the same exponent v·z to every term in each block.
The substitution above would scale each zero block by a common
factor, contradicting nonvanishing. This proves the rank assertion.
For (1) choose a row whose dot product with z is a nonzero integer
and apply the triangle inequality.

For (2), project the independent rows onto the discarded l coordinates
and one additional coordinate equal to the dot product on the remaining
coordinates with the integer vector t_remaining/d. This projection
has rank l+1. Choose l+1 rows giving a nonsingular projected matrix.
Expand its determinant in the last column. Multiplying by d permits
replacement of the last column by the full dot products with t,
since the discarded columns account for the difference. Each cofactor
is bounded by l^(l/2) by Hadamard, and the original determinant has
absolute value at least one. This proves (2). The same proof allows
errors in the retained coordinates, replacing h by h plus their total
absolute error, provided their integer approximants are not all zero.

## Consequence at the cubic size scale

For n ≤ K·8^a, the weighted bound gives R = O_K(1+M), where M counts
nonseed Mersenne primes of odd exponent. Their distinct prime indices
sum to at most a+1, so R = o(√a). This rules out a common step of
order √a or greater even after dropping any fixed number of costs and
allowing total error o(√a), with at least one nonzero approximant.
It leaves configurations with sufficiently varied costs open.

Run python3 -B experiments/h2_seed_rank.py to check block cancellation,
rank and the nearest-integer version of (1) for integer steps up to
twice the maximum cost on the known examples and 52 constructed
branching identities. The latter are polynomial tests only.
