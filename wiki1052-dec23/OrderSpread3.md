# The same primes must support many orders and receive many payments

Use natural logs. This removes the large A(E) alternative in
[ManyOrders2](ManyOrders2.md) with the **Dedekind zeta ERH input**
of [DenseDivisibility](DenseDivisibility.md). The argument is a
written implication. I checked the [scope of the external Lean
formalisation](https://raw.githubusercontent.com/openai/math/main/lean/docs/384.md)
and the [prime ideal estimate of Grenié and Molteni](https://arxiv.org/pdf/1312.4463#page=2),
without rebuilding the external proof. No abc or Vojta input is used.

## Binary consequence

Let a=ν₂(n) for a unitary perfect n. Let P consist of the simple
odd primes p≥T dividing 2^a+1, with simple meaning ν_p(n)=1.
Suppose ∑_{p∈P} 1/p≥δ>0 along a sequence with T tending to infinity.
For any fixed 1≤u<exp δ let R consist of the odd primes ℓ such that

* at least T^u distinct p in P satisfy ℓ | ord_p(2),
* at least T^u distinct p in P satisfy ℓ | p+1.

The two sets of witnesses at one ℓ are disjoint, since ord_p(2)
divides p−1. Every ℓ in R divides a and has ν_ℓ(n)≥T^u. In fact

    Σ_{ℓ∈R} 1/ℓ ≥ log log T − O_{δ,u}(1).                        (1)

Thus at least T^c different prime divisors of a have both properties
for some c=c(δ,u)>0, by Mertens and the prime number theorem.
The same proof with u=1 gives a uniform tail bound without assuming
positive mass. Put B=exp(Σ_{ℓ∈R} 1/ℓ). Then

    Σ_{p∈P} 1/p ≪ min(1, √(B/log T)).                           (2)

The cap by a constant in (2) uses unitary perfection. For
B≤log T a sharper version replaces the square root with

    (B/log T) [1+log(log T/B)]².                                (3)

For example B≪log log(3a) by splitting the prime divisors of a
at log(3a), applying Mertens below and counting above by the
product bound. Thus for T=(log(3a))^v with v→∞ the entire seed
reciprocal sum above T is O((1+log v)²/v). This estimate even
allows all odd primes dividing 2^a+1, without unitary perfection,
by (6) below. Equivalently a fixed positive mass above T forces
a≥exp(T^c) for some c>0.

There is also a **single-band conclusion**. For any fixed 0<η<1,
one can find X≥T with h=log log X and a set of primes ℓ≤X^η
of reciprocal sum at least

    h − 2 log h − log log h − O_η(1)                             (4)

such that both witness counts, now using only p in P∩[X,2X),
exceed X^(1−η). The band may depend on η. This strengthens the
conclusion of ManyOrders2 for this prime-ideal input.

Furthermore there is a set of at least h−O(√(h log h)) primes
dividing a on which **every assignment** of the two conditions
to individual primes holds for X^(1−o(1)) distinct p of the same
band, simultaneously for all assignments. The witness sets for
different assignments are disjoint.

Finally, with d_p=ord_p(2)/2 and H_p=ν_p(2^a+1) log₂ p, (1) and
the elementary layer calculation of ManyOrders2 imply

    max H_p + Σ H_p²/d_p ≪_δ a/log T,                           (5)

now over all seed primes, including smaller ones and higher powers.

## A bound for moving suppliers

In the general statement, assign each p in a set P of primes ≥T to
one of J prime bases b, using log b ≤ T^(1/2−ε) for fixed 0<ε<1/2
and b≠p. Write b(p) for its assigned base. Define R_M by the
two witness conditions above using ord_p(b(p)) and threshold M.
Put S_M=Σ_{ℓ∈R_M, ℓ>max(2,J)} 1/ℓ, B_M=log(2J) exp S_M.
Only finite P need be considered. If B_T≤log T then

    Σ_{p∈P} 1/p ≪_ε (B_T/log T) [1+log(log T/B_T)]².             (6)

Consequently at mass ≥δ, for every fixed 1≤u<exp δ,

    S_(T^u) ≥ log log T − log log(2J) − O_{ε,δ,u}(1).           (7)

This uses no relation between different assigned bases. For actual
suppliers with p | b(p)^e_b+1, all these odd ℓ divide the product
of their exponents. For simple p the second witness count bounds
ν_ℓ(n) from below. In particular (7) permits a growing list of
moving suppliers. When J=1 and b=2 one may fix ε=1/4.

The two witness conditions are both essential to the interpretation.
The earlier [CommonSupply](CommonSupply.md) imposes only the second.
The new step is to treat the two possible signs in a single sieve
while controlling the product of prime factors where a congruence
fails to give an order condition.

## A uniform split-prime count

Fix κ=ε/100. For X≥T let b be an allowed base. For any odd
squarefree d≤X^(4κ), the number of primes X≤p<2X, p≠b, with
d | p−1 and b a d-th power modulo p is

    ≪_ε X/[d φ(d) log X].                                      (8)

Indeed they split completely in K=ℚ(ζ_d,b^(1/d)), whose degree
is N=dφ(d). To check the degree even if b divides d, the
automorphisms over ℚ(ζ_d) act by multiplying the root by a subgroup
of the d-th roots of unity. If its size r were less than d, the
r-th power of the positive root would be in the cyclotomic field.
Then b^(1/ℓ) belongs to it for some odd prime ℓ|d/r. This is
impossible since x^ℓ−b is Eisenstein at b and its positive real
root generates a nonnormal extension, whereas every subfield of
an abelian Galois extension is Galois. The case d=1 is immediate.

The tower discriminant bound gives log |disc K| ≪ N log(2db),
using the power basis for the relative discriminant bound and
the cyclotomic discriminant bound d^φ(d). The primes in (8)
avoid bd and split since both defining polynomials split into
distinct linear factors. Each contributes N log p to ψ_K(2X).
The quoted prime ideal estimate gives an error before division by
N log X bounded by

    O(√X · N log X (log X + log b)) = o(X)

uniformly, since N≤X^(8κ) and log b≤X^(1/2−ε). This proves (8).

## One signed sieve on a band

For a fixed band [X,2X), choose any set Q of primes

    max(2,J)<ℓ≤y≤X^κ.

At each ℓ prescribe either an order test or a shift test. Count
primes p in this band that avoid every prescribed event, respectively
ℓ | ord_p(b(p)) or ℓ | p+1. The assignment can be chosen arbitrarily.
Writing V=exp(−Σ_{ℓ∈Q}1/ℓ), the count satisfies

    ≪_ε X/log X · V (1+log J+log(1/V)).                           (9)

There is also the bound O_ε(X √V/log X) independent of J. To
obtain a sharper J-uniform version of (9) below, we first explain
the two counts used in both estimates.

For each counted p let d be the product of all ℓ∈Q carrying the
order test for which p≡1 mod ℓ. For every other ℓ∈Q, p avoids
one specified nonzero class modulo ℓ, either 1 or −1. For each
factor ℓ of d, missing the order test implies b(p) is an ℓ-th
power modulo p. Since d is squarefree, b(p) is a d-th power,
as follows at once in the cyclic group modulo p.

For d≤X^(2κ), sieve m in p=dm+1. Up to (X/d)^(1/100) omit
the primes dividing 2d and forbid the residue making dm+1 zero.
For ℓ∈Q not dividing d forbid also the residue making dm+1 equal
to its specified nonzero class. The whole range Q lies below the
sieve cutoff. The elementary [two-residue Selberg estimate](../uniform1052/Suppliers.md#obtaining-the-medium-prime-factors)
and Mertens bound the count for a fixed d by

    ≪ X/log X · V ∏_{ℓ|d} 1/(ℓ−2).                              (10)

Indeed the starting length costs 1/d, the ordinary prime sieve
costs O(1/log X), and retaining neither forbidden class at ℓ|d
loses a factor ℓ/(ℓ−2). The extra factors (ℓ−2)/(ℓ−1) at all
primes of Q multiply to at most V. The error O(√(X/d)) is
absorbed because V≫1/log X. This sieve needs no information
about which supplier was chosen.

Independently (8) bounds the count for each such d>1 by

    ≪_ε X/log X · J/[d φ(d)].                                   (11)

Also, when d>Z for 1≤Z≤X^(2κ), multiply its prime factors up
to the first product exceeding Z, giving Z<d'≤Zy≤X^(3κ).
Use (11) for d' instead of d. The combined count for d>Z is

    ≪_ε X/log X · J/Z,                                          (12)

since Σ_{j>Z} 1/(j φ(j))≪1/Z by partial summation from
Σ_{j≤x} j/φ(j)≪x. The latter follows by expanding the ratio
as Σ_{r|j} μ²(r)/φ(r).

Take Z=J/V, which is ≤X^(2κ) for large X if Q is nonempty
since J<y and V≫1/log X. Sum (10) to Z and use (12) thereafter.
The product in (10) sums to O(log(2Z)) by the upper bound
∏_{3≤ℓ≤Z}(1+1/(ℓ−2))≪log(2Z) over primes. This proves (9).
For empty Q use the ordinary prime count.

In fact the cutoff ℓ>J yields

    count ≪_ε X/log X · V (1+log(1/V)).                           (13)

To see this retain in the last Euler product only ℓ>max(J,2).
It is O(log(2Z)/log(2J)) by Mertens. Since Z=J/V this proves
(13), and V(1+log(1/V))≪√V. This step avoids losing a factor
of J to a union bound over the suppliers.

## Summation and the band claim

First take threshold T in R_T. For X=T·2^j put y=(X/T)^κ
and use Q consisting of all primes in (max(2,J),y] outside R_T.
For each ℓ choose a test with fewer than T witnesses overall.
Remove its witnesses from the band, costing at most Ty primes
in total over the tests of this band. All remaining primes avoid
the chosen events. By Mertens,

    V ≪ min(1, B_T/j)     for j≥1,

where the constant can depend on κ. This covers y≤max(2,J) too.
For 0≤j≤C log log T, the ordinary prime bound gives reciprocal
cost O_ε((1+log log T)/log T) for a sufficiently large C=C(ε).
For larger j the discarded Ty/X sum to O(1/log T). By (13) and
monotonicity of v(1+log(1/v)) for 0<v≤1 the remaining cost is

    ≪_ε Σ_{j≥1} min(1,B_T/j) [1+log⁺(j/B_T)] / (log T+j).

For B_T≤log T this is O_ε of the right side of (6), by splitting
at B_T and log T and integrating. The early cost is also absorbed
since B_T≥log 2. This proves (6).

To see (7), the prime reciprocal mass below T^u is at most
log u+o(1) by Mertens. Restrict P to p≥T^u, leaving a fixed
positive mass. Apply (6) at T^u, noting that any witnesses in
this smaller set also qualify for the original count. Thus
B_(T^u)≫_{ε,δ,u} log T, proving (7). For binary (2) use
v(1+log(1/v))²≪√v and the constant upper bound on the reciprocal
sum of simple odd primes from ∏(1+1/p)≤2 for those primes.

For (4) take J=1 and a band with at least X/((log X)h²) members
of P. Such a band exists since the reciprocal cost of all thinner
bands is O(1/log log T). Use y=X^min(κ,η/2) and tests with at
most X^(1−η) witnesses **in this band**. Discarding their witnesses
costs O(X^(1−η/2)), negligible. Thus (13) gives

    1/h² ≪ V(1+log(1/V)),

so Σ_{ℓ∈Q}1/ℓ≤2 log h+log log h+O(1). Subtracting from the
prime harmonic sum h+O_η(1) through y proves (4).

## All binary choices on a common set of order divisors

Use the dense band from (4) and write

    U={primes ℓ : h⁶<ℓ≤X^(1/h²)},     H=Σ_{ℓ∈U}1/ℓ=h−O(log h).

For an odd prime p in the band, its support consists of all ℓ∈U
dividing p²−1. Its signed pattern records the support and the
residue p≡1 or −1 at each member. For binary seeds in our band,
discard all primes p where some ℓ∈U divides p−1 and misses
ord_p(2). By (8) applied to d=ℓ the number discarded is

    ≪ X/log X · Σ_{ℓ>h⁶} 1/(ℓ(ℓ−1)) ≪ X/((log X)h⁶).

Hence the two residues on a retained seed distinguish exactly
the two conditions in (1). In particular a prime ℓ at which the
positive residue is realised must divide a.

We give the combinatorial argument in detail. It extends the
one-sign profile estimate in [CommonSupply](CommonSupply.md).
For every support S⊆U of size r≤R=ceil(8h), put d=∏_{ℓ∈S}ℓ.
For any fixed signs, the number of primes in the band with
**exactly** this signed pattern is at most

    C X/(d log X) exp(−2H).                                     (14)

Indeed the signs determine one class c modulo d, coprime to d,
and d≤X^(R/h²). Sieve p=dm+c for primality and forbid also
the two residues ±1 at all ℓ∈U outside S. The Selberg calculation
used in (10) allows three forbidden classes, since all such ℓ
are large and the expected log modulus is at most
3 Σ_{ℓ≤Y^(1/100)}(log ℓ)/ℓ < log(Y^(1/8))/2 for Y=X/d.
The weight bound |λ_j|≤j and the crude remainder for pairs of
moduli j,k≤Y^(1/8), at most jk before the weights, give total
O(Y^(3/4)), negligible here. The ratio (ℓ−3)/(ℓ−1) is at most
exp(−2/ℓ). Omitting the primes of S costs a bounded factor since
r/h⁶=o(1). This proves (14). If the pattern is only required
on S and extra support is allowed, dropping the additional
restrictions gives C X/(d log X) instead.

Summing (14) over supports of size r and their 2^r signs gives
at most C X/log X times exp(−2H)(2H)^r/r!. For supports of
size at least R the inclusion bound at size R gives at most
C X/log X times (2H)^R/R!, exponentially small in h since
2eH/R<0.7 eventually, with e here Euler's number. Thus outside
o(X/((log X)h²)) primes the support size is

    r=2H+O(√(h log h)).

This uses the elementary exponential moment bound for a Poisson
variable of mean 2H, taking a sufficiently large absolute constant
in the window.

There are at most X^(10/h) patterns of size at most R for large X,
by d≤X^(R/h²) and the ≤2^R sign choices. Drop all patterns
containing fewer than X^(1−12/h) retained binary seeds each.
This costs ≤X^(1−2/h), negligible compared with the dense band.
There remain at least X/(2(log X)h²) seeds. Some one support S
in the window therefore has at least c 2^r/h² different retained
signs for an absolute c>0. Otherwise summing (14) with that
fraction of the signs at each support gives at most
Cc X/((log X)h²) by the Poisson sum, impossible for small c.

By the [Sauer–Shelah lemma](https://web.stanford.edu/class/stats300b/Notes/vc-dimension.pdf)
there is a subset of S of size at least r/2−O(√(r log h)) on
which the retained signs realise every assignment. Indeed if
no subset of size j is shattered, at most Σ_{i<j} binom(r,i)
patterns can be present. Taking j=floor(r/2−2√(r log h)) makes
this at most 2^r h^(−8) by the binomial tail bound. Each realised
assignment on the subset has at least one retained extension,
hence at least X^(1−12/h) witnesses. This gives the stated size
h−O(√(h log h)). For large X the subset is also eligible in (4).

The same proof in a dense band applies with assigned moving bases
if U is truncated below at max(h⁶,Jh⁶), using (8) and the union
bound over J for the deletion. The size becomes H−O(√(h log h))
provided H is comparable to h. For actual suppliers the selected primes then divide
the product of their exponents.

## Finite controls

For the first eleven prime bases b and odd primes p<3500 distinct
from b, take every nonempty subset of the odd primes dividing p−1
and missing ord_p(b). All 1,149 products d passed the test
b^((p−1)/d)≡1 mod p. On four labels all 65,535 nonempty families
of sign patterns satisfied the binomial bound at their computed
maximum shattered size. These checks cover combinatorial and
modular steps only.

## Limits

These conclusions force many simultaneous obligations on the same
primes, with no restriction on the factorisation of a. They do
not preclude an exponent a containing all those primes. Abundance
need also not escape through primes with a small list of suppliers.
Uniform finiteness is still open.
