# A logarithmic count for disjoint Mersenne outputs

Take the repeated rows in the [separation theorem](erdos1052-h2-pure-collision-2026-12-13.md):
the odd parts of p^e+1 are pairwise coprime squarefree Mersenne
products. Write b(X) for the number with e ≤ X and
L = ceil(log₂(X+1)). Without any bound on the bases,

    b(X) ≤ π(2L) + O(√L log(2L)) = O(L/log(2L)).

In fact π here can count only indices of Mersenne primes. The last
estimate uses the elementary prime counting upper bound. This replaces
the earlier polynomial count by a logarithmic one.

## Discarding short indices

Every e is an odd prime ℓ, p ≡ 3 modulo 4, and t=v₂(p+1)=v₂(ℓ+1)
by the separation proof. Discard rows with an output 2^i−1 for i≤2L.
At most π(2L) rows are lost because outputs are disjoint.

Write p+1=2^t D and C=(p^ℓ+1)/(p+1). Both D and C are products of
the remaining factors. In particular D ≡ σ modulo 2^(2L) for some
sign σ, and C ≡ −1 modulo 2^(2L) since C is 3 modulo 4. Set z=σ2^t.
Substituting p ≡ z−1 into p^ℓ+1 ≡ −(p+1) gives

    (1−z)^ℓ ≡ 1+z modulo 2^(2L+t).                         (1)

For each sign and t there is at most one possible ℓ: two solutions
would give v₂(ℓ−ℓ') ≥ 2L by lifting, since 1−z ≡ 1 modulo 4.
The separation theorem then gives at most one row per sign and t.

## Bounding t by truncating the logarithm

Use the convergent 2-adic series

    f(z) = 1 + log(1+z)/log(1−z)
         = (Σ_{j odd ≥1} 2 z^j/(j+1)) / (Σ_{j≥0} z^j/(j+1))
         = Σ_{j≥1} a_j z^j.

Taking logarithms of (1) gives ℓ+1 ≡ f(z) modulo 2^(2L).
Indeed the logarithm is additive on 1+4ℤ₂ by the formal power series
identity, and v₂(log(1+u))=v₂(u) there by strict dominance of u.
The denominator log(1−z) costs exactly t bits.

Three coefficient estimates suffice:

* v₂(a_j)=1−j. On replacing z by 2u and dividing f by 2, the
  numerator reduces to u and the denominator to 1+u modulo two.
  Every positive-degree coefficient is therefore odd.
* |a_j| ≤ 2^j in the ordinary absolute value by the coefficient
  recurrence, since the numerator coefficients are at most one
  and all nonconstant denominator coefficients are at most 1/2.
* The first m coefficients have common denominator dividing
  Q_m = ∏_{primes r≤m+1} r^floor(m/(r−1)). Indeed v_r(i+1) ≤ i/(r−1)
  since r^h ≥ 1+h(r−1). In the recurrence the degrees of multiplied
  coefficients add, so induction gives the denominator bound.
  Even summing over all integers gives log₂ Q_m = O(m log²(2m)).

For t≥3 the first two terms give

    ℓ+1 ≡ σ2^t − 2^(2t−1) modulo 2^(2t),

since t≤L and the tail starts at valuation 3t−2. Thus
2^L ≥ ℓ+1 ≥ 2^(2t−1)−2^t, implying t ≤ L/2+1.

Suppose along a sequence that t/(√L log(2L)) tends to infinity.
Take m=ceil(6L/(5t)). Then 1.2L ≤ mt ≤ 1.7L+1 and
log₂ Q_m + m + log₂(m+1) = o(t). Set S=Σ_{j=1}^m a_j z^j.
By the exact valuations the integer

    B = Q_m (S−ℓ−1)

is divisible by 2^h with h=min(2L,1+(m+1)(t−1)).
On the other hand the leading term of Q_m S has magnitude at least
2^(mt) by integrality and nonvanishing. All earlier terms together
have magnitude at most Q_m m 2^m 2^((m−1)t) = o(2^(mt)), and
Q_m(ℓ+1) ≤ 2^(L+o(t)) = o(2^(mt)). Thus B is nonzero with
log₂ |B| ≤ mt+o(t). This is impossible since h−mt ≥ t/3 for
sufficiently large L, by the bounds on mt and t. Hence
t = O(√L log(2L)), proving the count.

## Back to H2

For the b rows of the earlier cubic bound, the assigned costs of
C sum to at least log₂ C ≥ (ℓ−1) log₂ p−1 and at most a+1.
Thus ℓ ≤ a+3. Apart from at most one seed row, p^(ℓ−1) divides
W, giving ℓ ≤ 1+log₂ W for the others. Consequently if
Z = 4+min(a,log₂ W), then

    b = O(log Z / log log Z).

This controls only the rows with fully assigned Mersenne outputs.
Adding N+Ω(W) still bounds the other repeated rows as before.
Those terms and the simple rows are not uniformly controlled.

The exact checks in experiments/h2_pure_series.py verify the first
100 coefficient estimates and 800 modular evaluations against direct
modular exponentiation. The argument above is a written proof.
