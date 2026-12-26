# When many small primes divide a shifted power of two

Write log for log₂ and ln for the natural logarithm. Assume the
extended Riemann hypothesis for Dedekind zeta functions as specified
below. No primitive-root theorem is required for the first result.

**Dense divisibility lemma.** Fix ε>0 and δ>0. There are constants
A and C depending only on ε,δ such that if k,d,c are positive
integers, d,c odd, and at least δπ(x) primes p≤x divide 2^k d−c,
then

    x ≤ C [(log(2dc))^(2+ε) + (log(2k))^A].                      (1)

Here x≥2. The point is the polylogarithmic dependence on the
exponent, even when the two odd factors vary. We can assume δ≤1.

## Proof

Use the uniform estimate

    |ψ_K(x) − x| ≪ √x (log x log |Δ_K| + [K:ℚ] (log x)²)         (2)

for the sum of log norms of prime ideals over their powers of
norm at most x. See [Grenié and Molteni, pp. 1–2 and Theorem 1.1](https://arxiv.org/pdf/1312.4463#page=2).
Its hypothesis here is the [Dedekind zeta ERH recorded by OpenAI](https://github.com/openai/math/blob/main/lean/docs/384.md)
and [associated preprint](https://github.com/openai/math/tree/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026).
This note uses the statement as an external input. We have not
independently rebuilt that formal proof.

Write u=1/(2+ε). Fix ρ>0 with 4ρ<1/2−u. Choose a constant R>1
with 1/ln R<δ/2. It suffices to rule out, for sufficiently large x,

    log(2dc) ≤ x^u,          log(2k) ≤ x^(ρ/(2R)).

This gives A=2R/ρ. Let L consist of the primes ℓ between x^(ρ/R)
and x^ρ that do not divide k. By Mertens' theorem for primes,

    ∑_{ℓ in L} 1/(ℓ−1) = ln R + o(1) = μ + o(1).

Omitting prime divisors of k costs O(log(2k) x^(−ρ/R))=o(1).

### Most p−1 have a divisor in L

Give each prime p≤x weight ln p divided by the sum of those weights.
For m one prime in L or the product of two distinct such primes,

    ∑_{p≤x, p≡1 mod m} ln p = x/φ(m) + O(√x (log x)²).           (3)

Indeed in the cyclotomic field of conductor m the unramified
degree-one primes occur exactly at p≡1 modulo m with multiplicity
φ(m). Its discriminant is at most m^φ(m) in absolute value.
After division by φ(m), ramified primes contribute O((log x)²)
and prime powers or residue degrees ≥2 contribute O(√x log x)
by summing over rational primes ≤√x. Equation (2) gives (3).

For W(p)=#{ℓ in L : ℓ divides p−1}, equation (3) gives

    E W = μ+o(1),             E W² = μ²+μ+o(1).

The diagonal contributes the mean, the off-diagonal main terms
factor and ∑1/(ℓ−1)²=o(1). The total normalised error is
O(x^(2ρ−1/2)(log x)²)=o(1), by the prime number theorem.
Consequently the weight where W=0 is at most 1/μ+o(1) by
Chebyshev's inequality.

### Divisibility is rare on the remaining primes

Discard all p dividing 2dc, of total log weight O(x^u) before
normalisation. Suppose W(p)>0, p divides 2^k d−c, and ℓ in L
divides p−1. Write r=k mod ℓ, so 1≤r<ℓ. Put

    b = 2^r d c^(ℓ−1),       K = ℚ(ζ_ℓ, b^(1/ℓ)).

Then b is an ℓ-th power modulo p since b≡c^ℓ 2^(r−k).
The polynomial X^ℓ−b splits into distinct linear factors modulo p.
The field K has degree n=ℓ(ℓ−1). Indeed for any prime over 2 in
ℚ(ζ_ℓ) its normalised valuation on b is r, as ℓ is odd and 2 is
unramified. After adjoining the root its ramification index must
be divisible by ℓ, giving the full relative degree. The order
with basis ζ_ℓ^i b^(j/ℓ), 0≤i<ℓ−1, 0≤j<ℓ, has discriminant in
absolute value

    |Δ_{ℚ(ζ_ℓ)}|^ℓ · (ℓ^ℓ b^(ℓ−1))^(ℓ−1).

This follows from the power-basis discriminant and the tower
formula, or the tensor product of the two trace matrices. In
particular p divides neither this discriminant nor the index.
Reduction of the order modulo p is a product of n copies of the
prime field since both defining polynomials split without repeated
roots. Thus p splits completely in K. Also

    log |Δ_K| ≪ ℓ³ log(2dcℓ).

Each such p contributes n ln p to ψ_K(x). Using (2) and summing
over ℓ, even dropping the division by n in the error, bounds
their total logarithmic weight before normalisation by

    x ∑_{ℓ in L} 1/[ℓ(ℓ−1)] + O(x^(1/2+4ρ+u) (log x)²) = o(x).

The total possible weight fraction is therefore at most
1/μ+o(1)<δ/2+o(1). A set of δπ(x) primes has weight fraction
at least δ−o(1), by omitting the primes below x/(log x)².
This contradiction proves (1).

## Application to chains of odd prime powers

Suppose z>1 is odd and

    1+2^j(z−1),       1≤j≤h,

are powers of distinct odd primes. If z−1=2^v(2^k d−c) with
k≥1 and c,d odd positive, then for every ε>0,

    h ≪_ε (log(2dc))^(2+ε) + (log(2k))^A.                        (4)

Indeed the [two-square argument](AllRuns.md#uniform-modulus-by-excluding-two-squares)
forces every prime through h−⌈5 log(4h)⌉ with 2 primitive, apart
from at most two, to divide z−1. By [the base-2 Artin density input](ArtinForest.md#inputs-and-provenance)
these comprise more than one third of the primes up to h for
large h. Apply (1) with δ=1/3. In particular a run immediately
above 2^t d−1 for t≥2 has

    h ≪_ε (log(2d))^(2+ε) + (log(2t))^A

by taking k=t−1 and c=1. The proof does not require the prime
powers on the run to be simple or their exponents to be bounded.
