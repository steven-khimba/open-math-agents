# Orders at arbitrary binary exponents and a multiplicity bound

Use the conditional field and height inputs of [Sources17](Sources17.md)
and [SeedPaths17](SeedPaths17.md). All logs are binary. Put

    Y=2^a+1,      A=a if 4∤a and A=2a if 4|a,
    d=gcd(A,e),  G(e)=log gcd(Y,p^e+1).

The fixed-depth and unrestricted-depth conclusions of SeedPaths17
extend to **all** a as follows, with their respective hypotheses:

    G(e)=o(a)                    if e/d is even,
    G(e)=G(d)+o(a)               if e/d is odd.                        (1)

The bounded-radical variants there extend too. In particular for
a≡2 modulo four, exponents divisible by four give negligible gcd.
For 4|a, exponents divisible by 2^(ν₂(a)+2) do so. Also in the
visible-supplier setting of Sources17 the order of the supplier
modulo a visible seed divides 2A. Thus when e/d is odd all copies
at that seed already occur in p^d+1, by lifting at a prime larger
than the fixed exponent.

Here is another bound which requires **no path or unitary perfect
number**. For every odd prime p and even positive integer e with
e log p≤Ca for fixed C, if 4|a then

    Σ_(ℓ|Y, ℓ prime) ν_ℓ(p^e+1) log ℓ ≤ log p + o(a).                 (2)

The sum includes all copies even when ℓ occurs just once in Y.
For odd a the same proof gives (2) as well. If a≡2 modulo four,
the proof gives the weaker 2 log p+o(a) bound as detailed below.

## The field calculation

Consider a root β of 2^r T^N+1 with 0≤r<N, r=a mod N. Write

    g=gcd(N,r),   d₀=N/g,    u=r/g,    ζ=2^u β^d₀.

Then ζ^g=−1. Its order is 2s with s|g and g/s odd. Put E=ℚ(ζ)
and M=ℚ(μ∞). Over M the Galois group of M(β) acts by rotations
of order l dividing d₀. Hence β^l∈M, so 2^(lu/d₀) belongs to M.
Its reduced exponent denominator is at most two, by the nonnormal
real-radical argument of Sources17. Thus l=d₀ for d₀ odd. For
d₀ even, u is odd and β^(d₀/2) is in M, so l=d₀/2. For
D=l we have

    E(β) ∩ M = E(β^D),

since [E(β):E(β^D)]≤D and the composite degree over M is D.
Here E(β)=ℚ(β). When d₀ is odd the intersection is E and its
roots of unity have order dividing 2s. Otherwise consider the
square root β^(d₀/2) of ζ/2^u.

* For s odd the intersection is E(√−2) as in Sources17. Its roots
  of unity have orders dividing 2s because i is excluded locally
  at two and the field is contained in ℚ(μ_(8s)).
* For ν₂(s)=1 write ζ as ±i times an odd-order root of unity.
  Since (1±i)²=±2i the square root is already in E. The orders
  divide 2s.
* For 4|s the field E contains √2, so the intersection is exactly
  ℚ(μ_(4s)). The orders divide 4s.

Thus the orders always divide 2A. This includes r=0, for which
d₀=1. In particular an even exponent need not give negligible
gcd by the field test alone. In the last case the extra factor
of two really appears. For N=8,r=4 the polynomial

    Q(T)=16T⁸+1,     F(T)=Q(T)+2T³−8T⁷

satisfies Q | F⁸+1. Indeed at a root β, 2β² is primitive of
order eight, and 2β²−(2β²)³ is a square root of two. Thus
F(β) has order sixteen. For T=2,4,16 the values of F are
the primes 3089, 917633, 66572001281. This is a polynomial
control, with no assertion of infinitely many primes or of
reachability in a unitary perfect number.

## Consequence for paths

In the last polynomial case of SeedPaths17, a shared cyclotomic
index m divides 2e, does not divide e, and now divides 2A.
Thus m|2d and m∤d. This is impossible for e/d even, and in
the other case every such cyclotomic factor divides p^d+1.
All excluded resultants are nonzero and small. This proves
(1) because the source separation, first exit, and unreached
ancestry arguments do not depend on parity. Where e is unbounded,
the independent-source argument gives G(e)=o(a) directly, and
G(d)≤G(e) when e/d is odd. The largest-prime formulation in
Sources17 likewise follows by taking a witnessing subsequence
with the forbidden 2-part of the supplier exponent.

## Proof of the full multiplicity estimate

Pass to a violating ultrafilter. If the full power has negligible
height the estimate is immediate. If log p=o(a) the power p^e
is a small-support coordinate independent of 2^a. Mark the two
lines at their axes and the shifts by one. Both shifts must attain
full radical rate jointly, so the entire shared weight including
repetitions is negligible. Otherwise p has positive rate and e
is fixed. If p is transcendental over the small field with 2^a
adjoined, use the independent product with axes and the marks
T+1 and Z^e+1. The p-axis adds at most log p, while the last
mark adds at most log(p^e+1) minus the entire weight in (2),
since the shared primes were already counted. This gives (2).

It remains to consider p algebraic over the small field with 2^a
adjoined. As in the final paragraph of SeedPaths17, the torus
and termwise interpolation arguments give p=F(T) with T=2^floor(a/N),
small rational coefficients, fixed degree and F(0)≠0. We have
log p=deg(F) log T+o(a). All identities below are over the
rationals termwise. Put B(T)=2^r T^N+1. Denote by J the product
of the irreducible factors shared by B and F^e+1, taking their
**full multiplicities in F^e+1**. The weight on the left in (2)
is at most

    deg(J) log T+o(a).

Indeed after removing J the residual factors are coprime to B
with small resultants. Small resultants by themselves control
only the common radical. The reduced non-axis marks of the
residual factors have full radical rate up to o(a), by the
marked T-line with small coefficients and axes. Thus their
repeated parts cost o(a), and restoring any bounded fixed
polynomial multiplicities preserves this. A power of T costs
nothing at odd primes dividing Y. Denominators and scalar
factors contribute o(a), by fixed-degree height estimates.

Let k=ν₂(e)≥1, v=ν₂(g). For 4|a we show deg J≤deg F.
At a shared root β the value ξ=F(β) has order of 2-part
2^(k+1). The field description forces k≤v, except possibly
k=v+1 when d₀ is even and v≥2. The case v=0 is excluded.
The case v=1 with d₀ even cannot occur when 4|a, since
ν₂(r)=v would then force ν₂(a)=1.

Choose a single λ of order 2^(ν₂(N)−k+1). This order is
defined whenever a shared factor exists. For k≤v, multiplication
by λ^d₀ preserves the order of ζ, since its 2-part is
2^(v−k+1), strictly below the full 2-part 2^(v+1) of ζ.
Moreover [ℚ(β):E]=d₀. For odd d₀ this follows from the
intersection calculation, and for even d₀ and v≥2 the
intersection has degree two over E. Consequently the embedding
ζ↦λ^d₀ζ extends by β↦λβ. Here ξ belongs to E since its order
divides 2s. Writing ξ=ζ^j gives ν₂(j)=v−k, so

    F(λβ) = (λ^d₀)^j ξ = −ξ.

For k=v+1 we instead have λ^d₀=1 and λ^(d₀/2)=−1. The
embedding fixes E and negates β^(d₀/2). It negates the
primitive 4s-th root √(2^u) β^(d₀/2), and ξ is an odd
power of that root. The same displayed identity follows.

If β has multiplicity m in F^e+1, both F(T)−ξ and
F(λT)+ξ vanish to order m at β by separability of Z^e+1
and the indicated embedding. Therefore J divides

    F(λT)+F(T).

This polynomial has nonzero constant 2F(0), proving the degree
bound. For odd a the field test gives J=1 directly.

For a≡2 modulo four, a shared root for even e requires k=v=1.
When d₀ is odd the same rotation proof works. When d₀ is even,
β^(d₀/2) belongs to E and the degree over E is d₀/2.
The automorphism ζ↦−ζ fixes the odd part and conjugates i.
It changes β^(d₀/2) by a ratio ±i as seen from (1±i)²=±2i.
Thus either λ or its inverse gives the required embedding,
since λ^(d₀/2) is primitive fourth. Every shared root with
full multiplicity is covered by one of the two sums
F(λT)+F(T), F(λ^(-1)T)+F(T), giving deg J≤2deg F.
For example at a=4m+2 the polynomial p=2·2^m+1 has p²+1
equal to twice one of the two factors of 2^a+1. This explains
the difference in this argument. It does not assert an
infinite prime family.

## Audit notes

The family argument in Sources17 needs the general polynomial
version of Mixed9 at repeated vertices. It applies to each
individual edge since the next shift has nonzero constant
and the current prime is represented by a nonconstant
polynomial positive on the nonnegative axis. In the leak
argument one sums nonnegative terms first and uses summability
only to cancel the finite total. The proof does not imply
that every visible component is reached. For SeedPaths17
the fixed-depth restart at a last zero-rate base is justified
by its positive full rate when the next vertex is visible.
The finite-target approximation for an unreached supplier
uses full input multiplicities and does not assume tightness.
I found no counterexample to these arguments with the stated
inputs. The example Φ₆ | Φ₁₀³+1 in SeedPaths17 should be read
as a polynomial overlap. By itself it provides no sequence of
admissible primes witnessing a positive odd-exponent gcd.

I ran PARI/GP on all 300 pairs 1≤N≤24, 0≤r<N, factoring
T^N+2^r and checking roots of unity of every resulting field.
All 389 irreducible factors met the claimed order bound,
and eight exceeded 2g. I also checked Q | F⁸+1 exactly in
SymPy and tested the three displayed prime values. The checks
do not establish the external field and height hypotheses.
