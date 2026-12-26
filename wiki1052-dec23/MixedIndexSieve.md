# Counting exponents by groups of prime divisors

For odd x>1 write

    U(x,e) = ∏_{q odd prime} oddpart(q+1)^ν_q(x^e+1).

Fix C>0, δ≥0 and an integer b₀≥2. Use binary logs and let X=2^L.
For 0≤T≤L² the number of distinct exponents 2≤e≤X admitting
some odd x>1 with

    log x ≤ C L^δ,   max(ν₂(x−1),ν₂(x+1)) ≤ b₀,   log U(x,e) ≤ T

is at most

    2^O(√(T log L) + (log L)²),                                  (1)

with constants depending only on the indicated bounds. In particular
for any fixed C₀>0 and T=C₀L this is 2^O(√(L log L)).
The previous count had exponent O(√L log L). The improvement comes
from encoding a whole group of primes with a single cyclotomic factor.
The proof uses Matveev's theorem and the mixed valuation identity.

## Number of distinct primes

Even e have e=O(1+T) by the even-exponent inequality in
[AllExponent](AllExponent.md). For odd e use the squarefree subset
argument in [PrimePowerSieve](PrimePowerSieve.md#counting-arbitrary-exponents).
With k=ω(e), each subset of at least two primes above 2^(2b₀+2)
costs at least log 3, apart from at most k imprimitive indices.
Indeed a prime q dividing Φ_{2d}(x) has order 2d for x modulo q
unless q|d, in which case for squarefree d its order is 2d/q.
Thus each q|e can account for at most one imprimitive index.
The cyclotomic factors multiply inside x^e+1. Consequently

    2^(k−O_{b₀}(1)) − 2k − 1 ≤ T/log 3,     k=O(log L).

## Encoding a group

Let d≤X be squarefree with m≥1 prime factors, all greater than
2^R, where for a given cost bound 0≤V≤T we take

    R = C₂(√(V log L/m) + log L)

with C₂ sufficiently large depending on C,δ.

Suppose A=Φ_{2d}(x) has no imprimitive prime and define

    V(d) = Σ_{q|A} ν_q(A) log oddpart(q+1).

For fixed m=O(log L), the number of possible d
with V(d)≤V is at most

    2^O(√(m V log L) + m log L).                               (2)

The constants are uniform in the allowed bases.

Write H=log x, N=φ(d), s=μ(d), and list the prime factors q_i
of A in increasing order with multiplicities. Set

    B_j = (1+x^(−1))^(−s) ∏_{i≤j} q_i ∏_{i>j}(q_i+1) / x^N.

The complete ratio is

    B_last = ∏_{v|d, v>1} (1+x^(−v))^μ(d/v).

Its distance from one is O(2^(−z)), with z=H times the least
prime divisor of d, by summing the geometric tail. Every B_j
differs from one. For j≥1 the numerator has a prime q_i of
order 2d, hence coprime to x(x+1), the only possible denominator
support. For j=0 equality would require the odd part of
∏(q_i+1) to be at least x^(N−1), since
∏(q_i+1)=x^(N−s)(x+1)^s. This is impossible for large L
because N≥2^R and V≤L².

Let y be the smaller of z and the next log q_i, using z when
all copies have been processed. The number of copies is O(dH)
by the product formula. If 2^y exceeds twice this number plus
two, the remaining factors 1+1/q_i give

    0 < |B_j−1| ≪ (1+dH) 2^(−y).

The other case gives y=O(L) directly. Write W=Σ_{i≤j} log q_i,
M=1+L+H+T. Extract the powers of two and x in B_j. The remaining
rational coefficient has log height O(M+W) and the exponents
have absolute value O(dH). Applying [Matveev's theorem, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
to the coefficient, two and x, omitting units, gives

    y ≤ C₁ H L (M+W).

Thus with g=log(1+C₁ C L^(1+δ)), the i-th copy has log q_i
at most M·2^(ig) until the cutoff z is reached. Take

    a=(m+1)g,     h=max(1,ceil(√(2V/a))).

The first h copies exist below the cutoff for sufficiently large L.
Indeed log M=O(log L), and hg=O(√(V log L/m)+log L).
Reaching the cutoff earlier would imply z≤M·2^(hg), whereas
log z>R. The choice of C₂ gives hg+log M<R uniformly.

Writing q_i+1=2^t_i u_i, at least one i≤h satisfies

    log u_i + ai ≤ V/h + a(h+1)/2.

For each fixed i, t_i has at most 2M·2^(ig) possibilities.
The pair (u_i,t_i) determines q_i, and d is a product of m
distinct primes dividing q_i−1. There are at most
(M·2^(ig))^m such choices by counting the prime divisors.
The total log count is at most V/h+a(h+1)/2+O(m log L)
after summing over i. This proves (2).

## Partitioning the support

Write the primes in decreasing order r₁>...>r_k. Put

    R_i = 2C₂(√(T log L)/i² + log L).

Let l be the greatest i with log r_i>R_i, or zero if none.
Encode every prime beyond l individually. Their combined bit
cost is at most Σ_i (R_i+1)=O(√(T log L)+k log L).
For l<32 use the single-prime count of
[PrimePowerSieve](PrimePowerSieve.md#counting-arbitrary-exponents)
on the first l primes with cost bound T, at total cost
O(√(T log L)+log L) since l is bounded.

For l≥32 choose a uniform subset of size floor(l/2) and its
complement. Among subsets of either size, at most l indices
are imprimitive, since any imprimitive prime must belong to
the selected set of l primes. The sum of the costs V(d) over
each size is at most T. With B=binom(l,floor(l/2)), the
probability of an imprimitive index on either side is at most
2l/B. By averaging, the probability of either cost exceeding
T/l³ is at most 2l³/B, also for T=0 since all costs then vanish.
As B>2l+2l³ there is a partition avoiding both failures.
The inequality holds at 32 and persists since the central
binomial coefficient grows by a factor at least 3/2 at each
step, while the polynomial grows by a factor at most (33/32)³.

Apply (2) to each side with V=T/l³. Each prime has log at
least log r_l>R_l≥R since m≥l/3. Each group costs
O(√(T log L)+l log L) bits. Its product specifies its primes
by unique factorisation. The sizes, multiplicities and k cost
O((k+1)log L) bits since all are O(L). Using k=O(log L)
now proves (1).

## Implication for 1052

For nonseed odd bases in a unitary perfect number, the product
of U(x,e_x) is at most ZW by the
[shared-recipient estimate](PrimeExponentCost.md#paying-for-every-copy).
The count therefore applies to individual rows under the stated
size conditions. It allows arbitrary repetitions of an exponent
across different bases. A global bound on a=ν₂(n) remains open.

Finite checks covered 900 normalised cyclotomic factors, 57
imprimitive indices and the partition inequality for 32≤l≤500.
The general argument awaits independent review.
