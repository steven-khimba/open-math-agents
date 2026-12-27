# A cubic secondary term in counting all unitary perfect numbers

Write U(X) for the number of n≤X with σ*(n)=2n. Use natural logs and set

    N=log X,   L=log N,   h=log L,   K=N/L,   c₀=1/(2 log 2 log 3).

**Proposed theorem.** For every fixed 0<c<c₀, eventually

    U(X) ≤ exp((log 2) N/(L+c h³)).                              (1)

This improves the secondary term of [GlobalCount](GlobalCount.md)
without bounding VH, the number of seeds or the exponents. The leading
constant is unchanged and the estimate still grows without bound.
This is a written argument for review.

At a typical query many different exponents must be arithmetically
possible. Two thirds of the random choices also force a specific
smaller prime into the solution. We pass restrictions backwards along
this chain even when the smaller prime was queried earlier.

## Length and distribution of the description

Choose constants c<c'<C<c₀. Use the decoder of GlobalCount with

    Y=N/L³,      Z=N exp(C h³),     E=K h⁴/L.

Send exponents of all primes up to Y in a fixed header of
O(Y L)=O(K/L) bits. Queue the newly encountered larger prime
divisors of the successors of the present blocks, suppress duplicates
and process in deterministic order. Each queried prime has positive
exponent f, coded by f−1 ones and a zero. Factor its successor to
reveal the next candidates. Every prime of n is reached. Indeed the
product m of reached full powers contains the binary block, and
σ*(m) divides 2m by closure and the valuation identity. Since σ*(m)>m
this gives equality, leaving no further abundance for an omitted block.

Write S for the number of bits after the header, M for those at
medium primes Y<p≤Z. We have

    S≤N/(L−3h),     N ≥ (L−3h)M + (L+C h³)(S−M).

Strings of length S≤N/(L+c' h³) already satisfy the claimed count
with room to spare, even after the header. Every longer solution
has M≫K and has at most

    log(2n)−S log Y = O(K h³/L)                                 (2)

total weight in successor factors, giving each prime copy q weight
log q for q≤Y and log(q/Y) otherwise. This uses the complete
factorisation of σ*(n)=2n, including the additional copy at two.
In particular the number of successor-prime copies above Y is
exactly Σ_{p>Y} ν_p(n)=S, since unary length is multiplicity and
the extra copy at two lies below Y.
Call p deficient at f if p^f+1 has fewer than f prime copies above Y.
Each actually deficient query contributes at least log Y to (2),
so O(E) is a deliberately loose bound on their count.

## Predictable tests

Feed the decoder fair bits. Exponents are independent geometric
variables with Pr(f=j)=2^(−j) for j≥1. For a fixed test on the
current prime alone, write A for the number of medium queries
passing it. Fix small η>0. Except for strings of probability
exp(−Ω_η(E)), the following hold for any polynomial in h many
prescribed tests and j=O(h). Fix the family after choosing X
and before sampling any bits. The three bounds are as follows.

* the sum of exponents on the test is at most (2+η)A+E,
* the number of odd exponents there is at least (2/3−η)A−E,
* the number equal to j is at least 2^(−j−1) A−E.

For each test separately represent the stream by two independent
stacks of geometric variables, drawing from the first when the test
passes. Which stack to use is known before the query. Apply the
inequalities to all deterministic prefix lengths of that first stack
up to ceil(N/(L−3h)). For the first two use a fixed small exponential
tilt and the finite geometric moment near zero. For the third the
event is impossible unless the mean exceeds 2E, and otherwise the
binomial lower-tail bound applies. The union bound costs exp(o(E)).
This does not condition on decoding a solution. Stopped runs can
be given dummy queries for this calculation.

Work henceforth with long solutions satisfying these tests.
Taking all medium primes shows there are ≫K medium queries.
For each f≤O(h), the test of deficiency at f and the third
inequality give at most O(2^f E) medium queries deficient at f,
whether or not their actual exponent equals f.

## Propagating a rare set backwards

For a medium prime p define T(p) to be the prime factor above Y
of p+1, if present. It is unique since Z+1<Y², and is smaller
than p and medium. For any prescribed set B of medium primes let
A(B) count those actually queried. Every queried p in T⁻¹(B)
with odd exponent sends a copy to T(p), because p+1 divides
p^f+1. Therefore

    (2/3−η) A(T⁻¹(B))−E ≤ (2+η) A(B)+E.                          (3)

Indeed all recipients are queried and their total multiplicity
bounds these incoming copies. No ordering of queries is assumed.

Let λ=(2+η)/(2/3−η) and choose η and δ>0 sufficiently small that

    κ=(1−δ)²/(2 log 2 log λ)>C.

Take the nonnegative indices i with

    F_i=floor(((1−δ)h−i log λ)/log 2) ≥ 1,

and call the last index r. Let B_i be primes deficient at some
1≤f≤F_i. Apply (3) successively to B_i and its first i preimages.
These are only O(h²) tests, all known in advance. We obtain

    A(T^(−i)(B_i)) ≪ λ^i 2^F_i E ≤ L^(1−δ) E.

Their union costs O(K h⁵/L^δ)=o(K) queries. Missing T at any
required step is already deficiency at f=1 there. Consequently ≫K
distinct starts have chains p₀,...,p_r with p_{i+1}=T(p_i), and every
p_i passes every exponent test through F_i. The chain is defined
arithmetically even when an intermediate prime is absent from n.

## Sieving the whole chain

Write p_i+1=d_i p_{i+1} with d_i≥2. Telescoping gives

    ∏_{i<r} d_i = (p₀/p_r) ∏_{i<r}(1+1/p_i) ≤ 2Z/Y = R.

There are at most R(1+log R)^r such tuples by weighting with
the reciprocal product. For fixed tuple write p_i=P_i(t) as a
linear polynomial in t=p_r via P_i=d_i P_{i+1}−1 and P_r=t.
If D=∏d_i then 1≤t≤2Z/D. Every P_i has leading coefficient
at most R and constant term of absolute value smaller than its
leading coefficient, by induction.

Put W=exp(h^10), V=N^(1/h^6). For every tested f at p_i the
cofactor after removing f copies above Y from p_i^f+1 is at
most 2(Z/Y)^f<W. Thus primes W<ℓ≤V cannot divide any of

    Φ_(2f)(P_i(t)),       0≤i≤r,  1≤f≤F_i,                       (4)

since Φ_(2f)(x) divides x^f+1.

These polynomials are pairwise coprime over the complex numbers.
At a common root for i<j, both P_i and P_j have modulus one.
But P_i=A P_j−B with A≥2 and 1≤B≤A−1. Equality in the reverse
triangle inequality forces P_j=1, impossible for a primitive root
of order 2f≥2. At a single index the orders are distinct.
Each polynomial has degree O(h) and log coefficient height O(h⁴)
by expanding the product over roots of unity and using log R=O(h³).
The Sylvester determinant bounds every pairwise resultant in
absolute value by exp(O(h⁵))<W. Thus reductions remain disjoint
and all slopes are invertible for ℓ>W.

The number ρ(ℓ) of forbidden residues is consequently

    Σ_{i=0}^r Σ_{f=1}^{F_i} φ(2f) [ℓ≡1 mod 2f] = O(h³).

By [Siegel–Walfisz](https://mathworld.wolfram.com/Siegel-WalfiszTheorem.html)
and partial summation, uniformly for these moduli, the reciprocal
prime sum in each progression multiplied by φ(2f) is
log log V−log log W+o(1)=h+O(log h). Indeed 2f=O(h) and the
integrated exponential error from W onwards is o(1) even after
multiplication by O(h). Hence

    μ=Σ_{W<ℓ≤V} ρ(ℓ)/ℓ = (κ+o(1))h³

by summing the triangular array of F_i.

Truncate inclusion-exclusion at an even J between 20μ and 20μ+2.
For t≤2Z/D the main term is bounded by

    (2Z/D)(∏(1−ρ(ℓ)/ℓ)+Σ_{j>J} μ^j/j!) ≤ (4Z/D)exp(−μ).

The Chinese remainder theorem bounds total rounding error by
(J+1)(O(h³)V)^J=N^o(1). Summing over tuples costs at most
(1+log R)^r=exp(o(h³)) in the main term by the reciprocal
product bound, and N^o(1) overall in rounding errors. The resulting
number of possible starts is at most

    N exp((C−κ+o(1))h³) + N^o(1) = o(K),

contradicting the number of starts above.

## Removing the atypical descriptions

For a fixed header the successful descriptions are prefix-free
because the decoder stops deterministically. Each has probability
at least 2^(−ceil(N/(L−3h))). Long ones therefore number at most

    2^ceil(N/(L−3h)) exp(−Ω_η(E)).

Since E=K h⁴/L dominates the O(K/L) header and the O(K h³/L)
length difference, adding the short strings proves (1).


[Finite checks](check_chain58.py) cover the cyclotomic divisibilities,
nonzero resultants, disjoint residue counts and triangular sum in
small cases. [Their output](check_chain58.log) does not certify the
asymptotic argument.
