# A long chain needs prime support outside the binary successor

**Conditional result.** Let a≥1 and let

    x, 1+2(x−1), …, y=1+2^h(x−1)

be odd prime powers with pairwise distinct bases, x>1. Put
Y=2^a+1 and H=a+log₂ y. Then uniformly as H tends to infinity,

    h ≤ Σ_{q prime, q|y, q∤Y} log₂ q + o(H).                         (1)

In particular, if y=p^e with p dividing Y and log₂ y=O(a),
then **h=o(a)**. This covers every bounded e. For the maximal
odd chains in a unitary perfect number, put R=Σ_ends log₂ p
as in [Dispersion34](Dispersion34.md#scale-and-a-cut). Its
individual height bounds a+log₂ y=O(R) give **h=o(R)** uniformly
for every end with p dividing Y, with no restriction on e.
This does not assert h=o(a) when log₂ y/a is unbounded.

The main estimate (1) also works if only y is allowed to be a
general odd integer and the first h terms are powers of distinct
primes. For example, if log₂ y=O(a) and y divides V Y^B with
log₂ rad V=o(a), then h=o(a), independently of the size of B.
No assumption on the distribution of the radical of n is used.

The inputs are the rational-point case of the
[truncated Vojta inequality, Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249),
the [base-two primitive-root density](ArtinForest.md#inputs-and-provenance)
and the [Dedekind zeta ERH prime-ideal estimate](DenseDivisibility.md#proof)
used in this folder. This is a written conditional deduction. The
external proofs have not been independently rebuilt here. The
arithmetic argument adapts [DenseDivisibility](DenseDivisibility.md)
and [Shift24](Shift24.md#a-uniform-order-test) to fixed algebraic
roots. No finite-cover or stable-curve input is needed. Use binary
logs except when ln is displayed.

## A surface forces a fixed curve

Write E for the sum in (1). Suppose (1) fails by at least εH on
an infinite sequence for a fixed ε>0. If a stays bounded on a
subsequence, apply the same truncated
Vojta inequality on the line with boundary 0,1,∞ to y. Its
log canonical height is log y+O(1) and the count is at most
E+log Y+log y−h+O(1), contradicting the assumed gap. We may
therefore assume a tends to infinity. Write X=2^a. Take the
point (X,y) on the product
of two projective lines with reduced boundary

    X ∈ {0,∞,−1}   or   y ∈ {0,∞,1}.

This boundary has simple normal crossings and the log canonical
bundle is O(1,1), of height H+O(1). The truncated count for the
union is bounded above by

    1+log Y + E + log((y−1)/2^h) ≤ H + E − h + O(1).

In fact 2 is counted just once, all odd primes of y already in Y
are counted there, and 2^h divides y−1. Use the same ample
bundle O(1,1) and a fixed Vojta error smaller than ε/2. All
sufficiently large members of the sequence must lie on a fixed
proper closed subset. Pass to an irreducible curve containing
infinitely many distinct points. Both projections are nonconstant
because h≥εH and a tends to infinity. The curve is geometrically
integral since it has infinitely many rational points and distinct
geometric components could only meet in a finite set.

## The curve forces a polynomial of a power of two

On the smooth projective normalisation mark only the reduced
zeros and poles of X. The rational points lift outside a finite
set, and the truncated count is O(1), since X=2^a and the support
identity for this fixed morphism holds away from finitely many
primes. If the log canonical bundle had positive degree, use it
as the ample bundle with error 1/2. The curve case of the same
Vojta inequality would bound its height off a finite set, contrary
to infinitely many distinct rational points. Thus

    2g−2 + #geometric zeros and poles of X ≤ 0.

There is at least one of each. Hence the genus is zero and there
is a single zero and a single pole, both rational by uniqueness.
Choose a rational coordinate z with these as zero and pole. Then
X=c z^N for c∈ℚ* and a fixed positive integer N.

Pass to fixed r=a mod N and write w=⌊a/N⌋. The rational number
z/2^w has Nth power 2^r/c, so it too can be fixed. Consequently
y is a fixed rational function of 2^w. It is actually a polynomial
P(2^w) with P∈ℚ[T]. For a coprime presentation by integral
polynomials, the denominator value divides the numerator value
by integrality and therefore divides a fixed nonzero resultant
up to a fixed factor. It cannot have positive degree. In
particular log y=O(w), and h≥εH implies h≫w.

## A polynomial cannot support such a chain

Let Q=P−1, a fixed nonzero polynomial. Remove the monomial power
of T from Q and clear denominators. For all odd primes q≤h/3 for
which 2 has order q−1 we have q|x−1. Otherwise two of the first
h terms are divisible by q, by periodicity over a full set of
nonzero classes, contradicting distinct prime bases. Thus all
these primes divide the resulting integer polynomial evaluated
at 2^w. Removing a fixed finite set of primes has negligible cost.
We prove this is impossible even for h≥c₀w, any fixed c₀>0.

Set t=⌊h/3⌋, so w=O(t), w→∞. Denote the fixed integer polynomial
after removal of the monomial by A, with A(0)≠0. A nonzero
constant is immediate. Otherwise take one root β of each distinct
irreducible factor of A over ℚ and put E_β=ℚ(β). Outside a fixed
finite set, if q divides A(2^w) there is a degree-one prime of
one of the E_β above q where β reduces to 2^w. This follows by
reducing the minimal polynomial, excluding the denominators and
index of the order generated by an integral multiple of β.

For each β fix a place over 2 with integer-valued order v, and
write e=v(2)>0 and m=v(β). Let ρ=1/20 and choose a fixed M
with 1/ln M<1/4. Use primes ℓ between t^(ρ/M) and t^ρ, excluding
divisors of any ew−m over the finite root list, and primes
ramifying in one of the E_β. All the integers ew−m are nonzero
eventually and O(t). As in the
[second moment calculation](DenseDivisibility.md#most-p1-have-a-divisor-in-l),
the fraction by ln q weight of primes q≤t with no eligible ℓ|q−1
is at most 1/ln M+o(1). Indeed the exclusions cost
O(t^(−ρ/M) log t) in the reciprocal sum. The prime-ideal estimate
on cyclotomic fields of conductors ℓ and ℓℓ' for distinct eligible
primes gives mean ln M+o(1) and variance ln M+o(1) for the number
of eligible divisors of q−1. The error after normalising is
O(t^(2ρ−1/2)(log t)²) from those estimates, in addition to the
o(1) in the reciprocal prime sums. Apply Chebyshev's inequality.
By the primitive-root density and partial summation more than
one third of the prime weight has 2 primitive. Hence a positive
fraction must have both 2 primitive and an eligible divisor ℓ.

Fix β and ℓ, write r'=w mod ℓ in [0,ℓ−1], and choose a fixed
positive integer d with d/β integral in E_β. Put

    b=2^r' d^ℓ/β,       J=E_β(ζ_ℓ,b^(1/ℓ)).

Then [J:E_β]=ℓ(ℓ−1). Indeed the cyclotomic step has degree ℓ−1
by Eisenstein at a place above the unramified prime ℓ after
translating the cyclotomic polynomial by one. At the chosen
place above 2 the order of b is ew−m modulo ℓ, hence nonzero
modulo ℓ. Passing to the cyclotomic field multiplies this order
by an index prime to ℓ. Adjoining the radical therefore requires
ramification index divisible by ℓ, proving the degree.

The order over the integers of E_β generated by ζ_ℓ and the
radical has a product basis, since both defining degrees are
full. Its relative discriminant, up to sign, is

    disc(Φ_ℓ)^ℓ (ℓ^ℓ b^(ℓ−1))^(ℓ−1).

This follows by the tower discriminant formula for power bases.
The field discriminant divides the order discriminant. Taking
norms and including the fixed base discriminant gives
log |disc J| ≪_β ℓ³ log(2ℓ), since b has log norm O_β(ℓ).
Outside the fixed bad primes and ℓ the order is maximal locally
at the primes in question.

For a degree-one prime over q as above, with ℓ|q−1, b reduces
to d^ℓ 2^(r'−w), an ℓth power unit. Both defining polynomials
split into distinct linear factors over the residue field.
The product basis therefore gives ℓ(ℓ−1) degree-one primes of J
above this single prime of E_β. This does not require q to split
completely in E_β.

Each such q contributes at least ℓ(ℓ−1) ln q to the prime-ideal
sum ψ_J(t). Applying the estimate of DenseDivisibility (2) and
summing over the fixed β and eligible ℓ, even discarding the
division by ℓ(ℓ−1) in the error, bounds the total weight by

    O_A(t Σ_ℓ 1/(ℓ(ℓ−1)) + t^(1/2+4ρ)(log t)²) = o(t).

This contradicts the positive fraction above and proves the
polynomial exclusion, finishing (1).

## Limits of the conclusion

The argument excludes a fixed positive fraction of the scale in
one chain length. It does not sum the little-oh errors over an
unbounded list of chains. It gives no uniform rate of decay.
Only the direct support in Y is used, so a chain ending at a prime
paid solely by another odd head need not have short length by
this argument.
