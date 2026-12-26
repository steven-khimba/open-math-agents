# A uniform loss between T and T²

All logs are natural. Write a = v₂(n), X_p = p^v_p(n) for bases dividing a unitary perfect n, and use only odd p in abundance sums. Uniformly for sufficiently large real T,

    ∑_{T ≤ X_p < T²} log(1+1/X_p) ≤ log 2 − 1/1400.               (1)

The prime harmonic estimate alone gives log 2 + o(1). The saving comes from counting prime pairs q | p+1 inside the same window and using the single incoming copy available at a simple prime. The estimate allows arbitrarily many shared primes, even of unbounded exponent.

**Consequences.** For all sufficiently large a,

    ∑_{X_p < (10000(a+1))^(1/2.001)} log(1+1/X_p) ≥ 1/10000.     (2)

In particular the least odd full power is O(a^(1/2.001)). This improves the exponent 1/2 from the elementary counting argument. Further, if the abundance below T tends to zero along a sequence with T → ∞ and a → ∞, then

    ∑_{X_p ≥ T^2.001} log(1+1/X_p) ≥ 1/5000.

By [the common supply bound](CommonSupply.md#a-global-bound-using-only-primes-with-many-distinct-suppliers), the primes with at least T^2.001 distinct simple odd suppliers then have reciprocal sum ≥ log log T − O(1).

Indeed the interval from T² to T^2.001 costs at most log(2.001/2)+o(1) ≤ 1/2000+o(1) by Mertens. All higher powers with exponent ≥2 above T together contribute O(1/√T) by separating bases at √T. Total odd log abundance is log 2 − log(1+2^−a). Since 1/1400−1/2000>1/5000, the two outside portions together contribute at least 1/5000 eventually. In (2) take T equal to its threshold. At most a+1 odd powers occur by the valuation at 2, so the upper portion costs at most 1/10000.

## Large factors of a shifted prime

Put α=11/20, β=1−1/225000. We first prove that at least (0.22+o(1))x/log x primes p≤x have a prime q dividing p+1 with

    p^α < q ≤ p^β.                                                (3)

Here and below the asymptotic constants are conservative. The method is the classical logarithmic counting of large factors of shifted primes. We give the constants since a positive proportion is needed. The external inputs are the [Bombieri–Vinogradov theorem](https://kskedlaya.org/18.785/bombieri.pdf), [Brun–Titchmarsh, Theorem 3.9](https://ndl.ethernet.edu.et/bitstream/123456789/23715/1/Hugh%20L.%20Montgomery.pdf#page=109), the prime number theorem and Mertens estimates.

Sum log(p+1) over primes p≤x, obtaining x+o(x). Contributions from prime powers q^j with j≥2 beyond the first copy are o(x). For q^j ≤ √x use Brun–Titchmarsh and ∑_{q,j≥2} log q/φ(q^j)<∞. For larger powers use the integer count ≤(x+1)/q^j and convergence of the same series.

For first copies q≤z=√x/(log x)^B, Bombieri–Vinogradov with B sufficiently large gives

    ∑_{q≤z} log q · π(x;q,−1) = li(x) ∑_{q≤z} log q/(q−1) + o(x)
                               = (1/2+o(1)) x.

The prime counting form follows by partial summation from the maximal weighted theorem, choosing the log saving above three. For z<q≤x^α, Brun–Titchmarsh gives at most

    (2+o(1)) x / ((1−α) log x) · ∑_{z<q≤x^α} log q/(q−1)
       = (2/9+o(1)) x.

We also need to exclude extremely large q. Put ξ=1/200000. If q>x^(1−ξ) then p=mq−1 with even m≤2x^ξ. For each such m apply the [quadratic sieve calculation](../erdos1052-research/research/erdos1052/erdos1052-binary-transfer-support-tail.md#a-uniform-prime-pair-sieve) to q and mq−1 up to q≤(x+1)/m. At primes l≤x^(1/40) exclude ν(l)=2 residues except when l divides m, in which case exclude one, including l=2. Both primes counted exceed the sieve range. With squarefree moduli ≤x^(1/8), the unrestricted Selberg denominator weights have mean log modulus

    ∑ ν(l) log l/l ≤ (1/20+o(1)) log x.

Thus over half the weight survives truncation by Markov. For clarity the unrestricted weights are proportional to ∏_{l|d} ν(l)/(l−ν(l)). The linked quadratic form applies with g(l)=ν(l)/l on primes, and the same residue error O(x^1/2) since ν([d,e])/(g(d)g(e))≤de. The count is at most

    2(x+1)/m · ∏ (1−ν(l)/l) + O(x^1/2)
      ≤ 2(x+1)/φ(m) · (40/log x)² + O(x^1/2).

The product inequality uses 1−2/l ≤ (1−1/l)² and the reciprocal Euler product through y dominating the harmonic sum through y. Also ∑_{m≤u}1/φ(m) ≤ 3(1+log u) by expanding m/φ(m) as a divisor sum and using ∏_l (1+1/(l(l−1))) ≤ exp(1)<3. Summing and charging log(x+1) per pair costs at most (9600ξ+o(1))x.

The remaining coefficient is at least 1−1/2−2/9−9600ξ > 0.22. A prime above x^α occurs at most once in p+1. Discard p≤x/(log x)² at negligible cost. Then x^(1−ξ) ≤ p^β eventually, so division by log(x+1) proves (3).

## Counting the loss at either end of a pair

Call p simple if v_p(n)=1. Let D be the sum of 1/p over primes in [T,T²) that are absent or not simple. For p in [T^(1/α),T²) satisfying (3), the corresponding q is in [T,T²) too. There is only one such q for large p. By partial summation in (3) the sum of 1/p over these pairs is at least

    0.22 log(2α) − o(1) ≥ 0.22/11 − o(1).

The lower endpoint boundary term is O(1/log T). Nonsimple or absent p contribute at most D. For simple p and simple q, at most one p can supply that q by the unitary product identity. Since p≥q^(1/β), these pairs cost at most ∑_{q≥T} q^(−1/β) = o(1), even summing over integers.

Finally for each absent or nonsimple q, allow all primes p ≡ −1 modulo q between q^(1/β) and q^(1/α). Partial summation of Brun–Titchmarsh bounds their reciprocal sum by

    (2+o(1))/(q−1) · log((1/α−1)/(1/β−1)) + O(1/(q log q))
       ≤ 25/q

for large q, since log 225000 < 12.5. The error is uniform as q tends to infinity. Thus 26D ≥ 0.22/11 − o(1), giving liminf D ≥ 1/1300. Subtract D from the Mertens bound and include the higher powers at cost o(1) to obtain (1) with slack.

## Checks and limitations

[Lean](WindowLoss.lean) checks only the constant comparisons and tail subtraction ([output](WindowLoss.log)). Run python3 check_window.py for the [finite tests](window_controls.log) of weighted pair accounting on artificial sets and exact constants. The [test](check_window.py) uses a narrower interval for the small examples. It does not test the asymptotic distribution at the stated exponents. The analytic proof is written, without an effective starting threshold or a full Lean verification.

This window loss cannot simply be summed to get a uniform gap below log 2 on the whole half-line. The prime harmonic sum is unbounded across successive windows. Concentration on small fixed powers is also still possible.
