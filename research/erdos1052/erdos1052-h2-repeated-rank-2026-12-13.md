# A sublinear count of all repeated odd bases

For the [seed assignment](erdos1052-h2-seed-forks-2026-12-13.md)
put R = 1+|T|+log W+Σ_{q in T} log D_q, with binary logs and
D_q=(q+1)/2^t_q. Here t_q=v₂(X_q+1) for the full power X_q, so
D_q is integral even when the exponent is even (then t_q=1).
Write log^[j] for j iterations of log₂, clipping each result below at 1.

The number of repeated odd bases is O(R / log^[5] R), hence o(R)
as R grows. There is no separate allowance for non-Mersenne children.
For repeated bases of bounded exponent the estimate improves to
O(R log^[3] R / log^[2] R), without any radical theorem.

## A local statement

Write X=p^e for a repeated seed power. For its assigned children q_i,

    X+1 = w ∏ q_i,    q_i = D_i 2^t_i − 1,    m = number of children,
    K = 1 + m + log w + Σ log D_i.

Here w includes the binary part, unlike the odd residual used in
the assignment. We prove log^[5] X = O(K) with an absolute constant.
If m=0 this is immediate. If e is even every q_i is 1 modulo 4,
since −1 is a square modulo q_i, so every t_i=1 and log X ≤ K.
Below take e odd, e≥3, m≥1.

## Fixed and moderately large exponents

Allocate each selected q_i dividing p+1 to A and the others to B.
Since they are distinct, for integers U,V with UV=w,

    p+1 = U ∏_A q_i,    C(p) = V ∏_B q_i,
    C(y) = (y^e+1)/(y+1) = Σ_{j=0}^{e−1} (−y)^j.

The polynomial C is strictly positive on all real numbers, including
at −1 where its value is e. Form

    P(Z) = C(U ∏_A (D_i Z_i−1) − 1) − V ∏_B (D_i Z_i−1).

It vanishes at Z_i=2^t_i. It cannot vanish identically along any
rescaling Z_i=2^t_i x^z_i, x>0, with real z nonzero. A moving B
factor could be made zero, impossible by positivity. With B fixed,
the argument of C must be constant by continuity and finiteness of
the roots of C(y) minus a constant. A moving A factor could then be
made zero, changing the argument from p to −1.

Let h be the floor of log of the sum of absolute coefficients. The
norm is bounded by

    e (1+U ∏_A(1+D_i))^(e−1) + V ∏_B(1+D_i),

so h=O(eK). Sort monomials by their binary exponents α·t. Across
each gap larger than h, the lower partial sum is divisible by the
next power of two and smaller in absolute value, hence zero. Within
the resulting zero blocks the consecutive differences of α span
all m dimensions: an orthogonal nonzero z would rescale each block
by a common factor, contrary to the preceding paragraph.

Choose m independent differences. Their entries have magnitude at
most e and their dot products with t have magnitude at most h.
Cramer's rule gives max t_i ≤ m! e^(m−1) h. Hence for H=log X,

    H ≤ K + m m! e^(m−1) h.

For bounded e this gives log^[2] X = O_e(K log(2K)).
For e ≤ 2^(m+2) it gives log^[2] X = O(K²).

## Large exponents without a maximality assumption

For e ≥ 2^(m+2) put η=2^(−m−2). Use the
[effective radical theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Main.lean)
with its [stated threshold](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Statement.lean)

    s=2^ceil(64000/η),    d=2^(s^50),    Z=2^(d^3).

For a coprime positive sum with total b and ln b ≥ Z, its radical
has binary log greater than (1−η) log b. This is the only external
arithmetic input. Unlike the [neighbourhood estimate](erdos1052-h2-local-expansion-2026-12-13.md)
we need no maximal source or information about child exponents.

Sort q_i increasingly. For 1≤j≤m replace an entire suffix:

    Y = w ∏_{i<j} q_i ∏_{i≥j} (q_i+1),    g=gcd(X,Y),    b=Y/g.

Since q_j ≤ X (w is even), we have

    0 < (Y−X)/Y ≤ 1/(X+1) + Σ_{i≥j} 1/(q_i+1) ≤ (m+1)/q_j,
    log Y ≤ H+m+1.

The radical of XY divides 2p w ∏ D_i ∏_{i<j} q_i.
If ln b ≥ Z apply the theorem to X/g + (Y−X)/g = b, bounding
the radical of the difference by (Y−X)/g ≤ b(m+1)/q_j.
Otherwise q_j ≤ b(m+1) by integrality. In either case, for
z_j=log q_j,

    z_j ≤ 2Z + 4K + H/e + ηH + Σ_{i<j} z_i.

Iterating gives H ≤ K + (2^m−1)(2Z+4K+H/e+ηH). The coefficient
of H on the right is at most 1/2. Hence H=O(2^m(Z+K)), giving
log^[5] X = O(K) by the displayed tower. The enormous threshold
makes this an asymptotic estimate.

## Summation

The sum of K over repeated seed rows is O(R). Indeed at most one
seed row has X+1 a pure power of two since seed costs are at most
two. All other seed rows consume at least one of the |T|+Ω(W)
odd copies. Their binary costs are at most twice their count,
the odd parts of w multiply to a divisor of W and assigned children
are disjoint.

There are at most √R distinct powers below √R. Above that threshold
each repeated seed row consumes Ω(log^[5] R) of K. For bounded e,
inverting K log(2K) gives Ω_e(log^[2] R / log^[3] R) instead.
Repeated nonseed bases have product dividing W, so at most √R
are below √R and the rest number O(R/log R). This proves both
counts. Simple rows and the total size of R remain unrestricted,
so this is not a uniform solution of H2.

The exact checks in experiments/h2_repeated_rank.py exercise 216
assignments with A empty, B empty or both occupied. They check
the norm, block cancellations, rank, suffix gaps and radical
divisibility. They do not verify the effective radical theorem or
replace a Lean proof of this deduction.
