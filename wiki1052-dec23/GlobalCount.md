# A secondary saving in counting all unitary perfect numbers

Write U(X) for the number of n≤X with σ*(n)=2n, and set

    N=log X,    L=log N,    h=log L,    K=N/L,
    D=max{τ(F) : 1≤F≤h, F odd}.

Here τ counts divisors and the logs are natural. For every fixed
0<ε<1, for all sufficiently large X,

    log U(X) ≤ (log 2) N / (L+(1−ε)D h).                         (1)

There is no restriction on Δ or on the exponents. Since D→∞,
this saves any fixed multiple of h in the denominator compared
with the straightforward composition count. It does not improve
the leading constant or imply finiteness. No priority claim is
made. The general strategy is related to the description of
[Wirsing's method for ordinary perfect numbers](https://www.pollack-math.net/gcdnsigmasequel.pdf)
and our [unitary reconstruction lemma](SparseNumbers.md).

## Describing a solution

Call primes up to Y=N/L³ small. Send the exponent (including zero)
of each small prime using a fixed O(L) bits. Even without counting
primes this costs O(K/L) bits. Choose an odd F attaining D, and set

    C=(1−ε/3)D,    Z=N L^C.

Call primes in (Y,Z] medium. Starting with all present small rows,
queue the prime divisors above Y of their successors. Use a fixed
order and never queue a prime twice. For every popped prime p
send its positive exponent f as f−1 ones and a terminating zero.
Factor p^f+1 and queue new primes as before. As in SparseNumbers,
all primes of n are reached. Indeed 2|n, and the full powers
reached form a unitary divisor m with σ*(m)|2m, forcing m=n.
No factorisation speed is assumed.

Write S for the number of unary bits. We always have

    S ≤ N/(L−3h) = K(1+O(h/L)).

If S≤N/(L+(1−ε/2)D h), counting all strings up to that length
including the small-prime header proves (1) with room to spare.
Otherwise the small rows have total log height at most

    N−(L−3h)S = O(K D h).                                        (2)

Also the number S_m of bits spent on medium primes satisfies

    N ≥ (L−3h)S_m+(L+C h)(S−S_m).

Substituting the lower bound on S gives S_m≥c_ε K for some
positive constant c_ε, since C−(1−ε/2)D=εD/6.

## A rare output pattern

Only o(K L^(−0.8)) medium primes p can have at least F prime
factors above Y in p^F+1, counting multiplicity. Indeed after
removing F such copies the cofactor is at most 2L^((C+3)F).
Thus p(p^F+1) must avoid all prime divisors r in

    W=L^((C+3)F+2) < r ≤ V=N^(1/h^4).

Here F,D≤h, so W<V<Y for large X. For r in this interval
the number of forbidden residue classes is

    ρ(r)=1+gcd(F,r−1)=1+Σ_{d|F, d|r−1} φ(d).

This follows by replacing p by −p in the cyclic group since F
is odd. By [Siegel–Walfisz](https://mathworld.wolfram.com/Siegel-WalfiszTheorem.html)
and partial summation, uniformly for d|F,

    φ(d) Σ_{W<r≤V prime, r≡1 mod d} 1/r
       = log log V−log log W+o(1)=h+O(log h).

Indeed d≤h≤log W, so the error after multiplication by φ(d)
is O(h (1+√log W) exp(−c√log W)) for some c>0. Hence
μ=Σ ρ(r)/r=(D+1)(h+O(log h)).

For clarity a short inclusion-exclusion proof suffices. Truncate
at an even integer J between 20μ and 20μ+2. The upper Bonferroni
sum for integers through Z has main term at most

    Z(∏(1−ρ(r)/r)+Σ_{j>J} μ^j/j!) ≤ 2Z exp(−μ).

Use j!≥(j/e)^j for the tail. By the Chinese remainder theorem
the total rounding error is at most (J+1)((1+F)V)^J=N^o(1)
since J=O(h²). Now C=(1−ε/3)D and D→∞, giving the asserted
bound after comparison with K=N/L.

For the remaining medium primes of exponent F we need an
aggregate estimate, since an output prime may exceed Z. Give each
prime copy q of any successor the nonnegative weight log q if q≤Y
and log(q/Y) otherwise. By σ*(n)=2n the total over all outputs is

    log(2n)−S log Y ≤ log 2 + N−(L−3h)S = O(K D h).

Each remaining medium prime p of exponent F has at most F−1
output copies above Y, so its outputs have weight at least
log(p^F+1)−(F−1)log Y ≥ log Y. Thus there are at most
O(K D h/L) further medium queries of exponent F.
In total the number of such queries is o(K 2^(−F)), because
2^(−F)≥L^(−log 2) and D≤h.

## From the arithmetic restriction to a count

For each fixed header feed the decoder independent fair bits,
padding every possible successful unary string to length
ceil(N/(L−3h)). After a stop continue with dummy queries if
needed. The next prime and whether it is medium are known before
the next bits are read. Equivalently use two independent infinite
stacks of geometric exponents, one for medium queries and one
for all others, each with Pr(f=j)=2^(−j) for j≥1.
This representation preserves the distribution of the whole
stream. It avoids conditioning on completing a valid solution.

For the first m=floor(c_ε K/4) entries of the medium stack the
probability that their sum exceeds c_ε K is exp(−Ω_ε(K)) by
the exponential moment bound (the moment at log(4/3) is 2).
Unless that happens, a long solution with S_m≥c_ε K uses at
least m entries. Among the first m entries, the number equal to
F is binomial with mean m 2^(−F). The probability of at most
half the mean is exp(−Ω_ε(K 2^(−F))) by the binomial tail bound.
All long solutions are in the union of these two events.

The number of padded strings per header is consequently at most

    2^ceil(N/(L−3h)) exp(−Ω_ε(K L^(−log 2))).

Successful descriptions are prefix-free for fixed header since
the decoder stops deterministically, so padding cannot identify
two solutions. The saving dominates both the header and the
O(K D h/L) difference from the target in (1). Combining the
short and long counts proves the claim.

[Local arithmetic checks](check_second_deficiency.py) and [output](second_deficiency.log)
exercise finite identities. They do not prove the asymptotic estimates.
