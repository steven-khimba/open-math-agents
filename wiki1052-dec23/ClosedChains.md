# Distinct seeds touching a split, or very long chains

Let n be unitary perfect, a=ν₂(n)=km with k a power of two and
m odd. Write T=τ(m), h=Ω(m), w=ω(m), counting divisors, prime
factors with multiplicity and distinct prime factors respectively.
A seed p divides Y=2^a+1. A split prime receives factors from
two or more distinct rows X_v+1, including 2 as a supplier,
where X_v is the full power of v in n.

Count a seed once if it is split or if, following odd payments
from it through nonsplit recipients, a split prime can be reached.
Write R for this number. It is the number of distinct seed primes
whose trees touch the first split, regardless of how many recipients,
copies or steps occur in one such tree. No restriction is imposed
on any binary step, including steps of size nine and above.

**Result.** With absolute constants,

    h ≪ 1+R,       T ≪ (1+R)^(1+1/77926).                         (1)

The second bound improves to **T ≪ 1+R whenever 2^23 does not
divide a**, with no size hypothesis. The first bound uses only
elementary arguments. The second uses
the finite residue calculation in [LongStem](LongStem.md).
That note counted the total number of prime copies paid at the
first split. Here a single seed contributes at most one.

There is a further alternative independent of that calculation.
Along any sequence with T→∞ and R=o(T), for every fixed C>0
and all sufficiently large terms there are at least T/16
vertex-disjoint paths, each of length in vertices at least

    √a exp(C (ln a)^(3/4) (ln ln a)^(1/4)).                         (2)

Every vertex on these paths has log₂ X at least the same bound.
Each path starts at a Mersenne prime and goes upwards by
X ↦ 2^t X−1 through full powers of distinct primes. All these
paths lie inside untouched seed trees. For bounded w one can
replace (2) by a^(1−ε) for every fixed ε>0 if the proportion
is allowed to depend on ε and the bound on w.

In particular, suppose for some fixed C₀>0 all such paths have
length at most √a exp(C₀ (ln a)^(3/4) (ln ln a)^(1/4)), or suppose

    log₂ n ≤ a exp(C₀ (ln a)^(3/4) (ln ln a)^(1/4)).

Then T ≪_{C₀} 1+R. Otherwise apply (2) along a sequence with
R=o(T) and C>C₀. In the size case sum the log heights on one path.
The conclusions allow unbounded R and do not settle finiteness.

**Stronger count.** All statements remain valid with R replaced by
B, the number of different first indices ord_p(2^k)/2 among those
R seeds. We prove this stronger form throughout, and B≤R gives
the assertions above. In particular the long-chain conclusion
holds when B=o(T), even if R is very large. The
[payment-size consequence](LayerPayments.md) uses this form.

## 1. Assign even the split seeds to a single index

For each d|m put

    F_d=Φ_{2d}(2^k),   N_d=kφ(d),   g_d=kd/rad(d).

Assign each seed r to its **first** index i=ord_r(2^k)/2.
Write H_d for the product of the full r-parts of Y assigned
to d. Every r, including a split seed, occurs initially in F_i
and subsequently once in each F_{i r^j}, j≥1, i r^j|m, by
lifting. Thus at most w indices gain copies and at most h lose
copies in going from F to H. Among squarefree indices at most
2w change. Exactly B indices contain a counted seed. A single such index
is discarded once regardless of how many seeds it contains.

At every other index the odd vertices of its trees form a
disjoint closed forest with root product H_d. Indeed a nonsplit
odd recipient receives its full power from one supplier, and
its power strictly decreases on a downward link. No odd payment
escapes. Its abundance is

    A_d = ∏ (1+1/X) = 2^S / H_d,          S=∑ ν₂(X+1).

Products of these abundances are less than two by unitary
perfection. At an unchanged index H_d=F_d. With x=2^g_d,

    F_d/2^N_d = ∏_{s|rad(d)} (1+x^(−s))^μ(rad(d)/s).

For d>1 the first term after s=1 dominates the remaining log
terms and has opposite sign to the first. Indeed at the smallest
prime s dividing d, ln(1+x^(−s)) ≥ x^(−s)/2, while the
subsequent odd integers contribute at most x^(−s)/(x²−1).
This also shows that s=1 fixes the overall sign. For even ω(d)
the ratio lies in (1,3/2], including d=1. Hence an untouched
unchanged index of this sign has A_d≥4/3. At most two occur.

Writing E for the count of even-support indices, we obtain

    2^(w−1) ≤ B + 2w + 2    (w>0),       E ≤ B + w + h + 2.       (3)

In particular w≪1+B. These arguments change the assignment in
[the split-layer calculation](../erdos1052-research/research/erdos1052/erdos1052-split-transfer-layers.md)
so that all copies of a split seed are charged together.

## 2. Counting pure prime-power indices

For d=ℓ^j, g=kℓ^(j−1), the uncorrected product is
F_d=(x^ℓ+1)/(x+1). Discard indices that gain copies or contain
counted seeds, at most w+B in total. Also discard the at most
two forests containing bases 3 or 11. These deductions use the
[consecutive and overlap tests](../erdos1052-research/research/erdos1052/erdos1052-split-transfer-layers.md)
with the following details.

If ℓ does not divide 2^k+1, no such index loses copies. At
large g a closed forest has A_d=(1+1/x)/(1+x^(−ℓ)).
The terminal argument below forces the leaf 2x−1 and its
unary parent 4x−3. Indeed the leaf offsets are distinct,
and for even g they are odd. Without offset 1 the normalised
sum below is at most 1/3. Without its step of size one the
first path contributes at most 1/2+1/8, since all steps are
odd. The other paths contribute at most 1/3. These bounds
are separated from one. The steps are odd because every
vertex and its successor avoid divisibility by 3. Thus
each vertex is 1 modulo 3 and the row identity forces odd
steps. Odd g is impossible by the same sum, at most 2/3.

Now g cannot be 2 modulo 3 or −1 modulo 5 since g+1 is prime.
It cannot be 1 modulo 5 for even g since then 11 divides 4x−3.
At least one member of each consecutive pair of sufficiently
large g=kℓ^(j−1) fails these tests. For k=1 all g are odd, already excluded.
For k=2^b with b odd, if ℓ≠3 the even powers of ℓ give g≡2
modulo 3. If ℓ=3 the odd powers give g≡±1 modulo 5.
For b positive even, if ℓ≠5 the even powers of ℓ give g≡±1
modulo 5. If ℓ=5 the odd powers give g≡2 modulo 3. See the
[consecutive-layer argument](../erdos1052-research/research/erdos1052/erdos1052-split-transfer-layers.md#consecutive-negative-layers-at-full-prime-powers). This costs
at most a constant number of unpaired or small indices per ℓ.

If ℓ divides 2^k+1, each index loses one copy of ℓ. For j≥2
write δ=ℓ/2^floor(log₂ ℓ)−1. Since x≥(ℓ−1)^ℓ and δ≥1/ℓ,
the unique normalisation in [1,2) gives

    1+δ < A_d=(1+δ)(1+1/x)/(1+x^(−ℓ)) ≤ 1+2δ.

Indeed x≥2ℓ, and 1+δ≤2−1/2^floor(log₂ ℓ), so the middle
expression is below two. Each terminal z has z≥1/(2δ).
Choose one child per nonleaf. This partitions the forest into
paths ending at distinct terminals, each a Mersenne prime.
The sum of reciprocals along the path from z is at most
2/(z−1)≤4/(z+1) by doubling X−1. If all z+1≥32/δ, summing
over distinct powers of two gives ln A_d≤δ/4, whereas
ln(1+δ)≥δ/2. Thus each surviving index uses a different power
of two in (1/(2δ),32/δ), at most a constant number per ℓ.

Consequently h≪1+B+w≪1+B and E≪1+B. For w even, 2E≥T by
the divisor parity formula below. For w<77926, at most
13,000,000·2^w indices have g<13,000,000, and at most
12,600,000 disjoint forests contain a base ≤12,600,000.
[LongStem's local lemma](LongStem.md#local-claim) excludes every
other unchanged untouched odd-support index. For w odd ≥77927,
pair divisors omitting a prime of least exponent with their
multiples by that prime. If the exponent is s−1 then E≥T/s
and s^77927≤T. This proves (1).

### An obstruction from the first binary factor

Take k≤2^22 and an unchanged untouched odd-support layer above
the size and base cutoffs in LongStem. The proof of its
[compulsory run](LongStem.md#repeating-the-test-with-the-longer-first-path)
forces all X_e=2^e(2^g−1)+1 for 1≤e≤12,600,000. Here g/k is odd.
At e=2k−1 the entire integer 2^k+1 divides X_e, since modulo it

    X_e ≡ 2^(2k−1)(−1−1)+1 = 1−2^(2k) ≡ 0.

Every prime dividing 2^k+1 is a seed of first index 1. It cannot
occur in this forest. A root has first index d>1 and a nonroot
already has a full odd supplier. Therefore all such layers are
excluded. The small-g count O(2^w) is O(1+B) by (3), the
small-base count is absolute and the corrections cost O(w+h).
This proves the stated linear bound for k≤2^22, and hence also with R.

## 3. A long path inside one closed forest

Suppose ω(d) is odd, H_d=F_d and no seed at d is counted.
For g=g_d sufficiently large, put x=2^g and N=N_d. The sign
calculation forces S=N and

    ln(1+1/x)−2/x³ ≤ ln A_d < ln(1+1/x).

All full powers X exceed x. Each leaf is 2^(g+e)−1 for e≥1,
a Mersenne prime, since no odd proper power plus one is a power
of two (use modulo eight for even exponents and factorisation
for odd exponents). These leaves have distinct indices.

Keep each path from a leaf up to but excluding its first
branching parent. Increase e by the step t on each move up.
Write α=∑2^(−e) over all these vertices. As in
[LongStem](LongStem.md#the-required-accuracy),

    1−10/x < α < 1.                                               (4)

Indeed the row on scale e is 2^e x−c with 1≤c<2^e. Its log
contribution lies between 2^(−e)/x and 2^(−e)/(x−1). To bound
the omitted vertices, partition the full forest by choosing one
child at each parent. On a path from leaf z the first branching
vertex y has y+1≥2(x+1)z, hence y−1≥2xz. Subsequent powers minus
one at least double. The omitted sum is ≤∑_z 1/(xz)≤2 ln(A_d)/x. These
estimates prove (4) and do not limit the number of vertices.

For any odd-support index with g odd, each **starting** offset
e is even since the Mersenne index g+e is an odd prime. There
is at most one start per e. All subsequent offsets on this path
are strictly increasing integers, of either parity. Its entire
contribution is at most ∑_{j≥e}2^(−j)=2^(1−e). Summing over
even starts e≥2 gives 2/3, contradicting (4). This applies
regardless of the number of distinct primes in d.

Now sort the summands in α by decreasing weight, with repetitions.
After subtracting each term 2^(−e) from the deficit, the current
deficit is a positive integral multiple of that term. Hence
δ_new≥2^(−e) and δ_old=δ_new+2^(−e)≤2δ_new. If there are v terms, 2^(−v)≤1−α<10·2^(−g), whence
v≥g−3. There are at most N/(g+1)≤φ(rad(d)) leaves by counting
their binary steps in S=N. **One unary path therefore has at least**

    (g−3)/φ(rad(d)) ≥ (g−3)/rad(m)                                (5)

vertices. All of them have log₂ X>g. This uses the precision
of the approximation through all g places, beyond the first
missing scale of LongStem.

## 4. Many layers have large g at the same time

Suppose T→∞ and B=o(T). By (3) and Section 2, h+w=o(T)
and E=o(T). For p|m write e_p=ν_p(m). Multiplying the signed
divisor counts gives

    2E/T = 1 + (−1)^w ∏_{p|m} (1−2/(e_p+1)).

Thus w is eventually odd, and ∑1/e_p=o(1) since the product
tends to one and 1−z≤exp(−z). In particular all exponents
grow uniformly. Also w=1 is excluded by h=o(T).

Choose d uniformly among divisors of m. The variable
Z=ln d−(ln m)/2 is a sum of independent symmetric variables
(equidistant points on each centred interval). Its variance is

    σ² = ∑ e_p(e_p+2)(ln p)²/12.

Its fourth moment is at most 3σ⁴. For an unweighted centred
uniform integer coordinate on 0,...,e the fourth moment is
e(e+2)(3e²+6e−4)/240 by summation, at most three times its
variance squared. The mixed contributions for independent
centred summands are six times the paired products of variances.
At least 3σ²/4 of the second moment lies on |Z|≥σ/2. By
Cauchy–Schwarz and symmetry,

    Pr(Z≥σ/2) ≥ 3/32.

By Cauchy–Schwarz again,

    ln rad(m) ≤ √12 σ (∑ 1/e_p²)^(1/2) = o(σ),
    w² ln(2w) ≪ (∑ √(ln p))² ≤ ln m ∑ 1/e_p = o(ln m).

For the first inequality on the second line, at least half the
primes exceed w/2. Thus w=o(√(ln m/ln ln m)), by separating
w≤(ln m)^(1/4) from larger w. Since ln m≤√(12w)σ,

    σ / [(ln m)^(3/4) (ln ln m)^(1/4)] → ∞.

All but o(T) indices are unchanged, untouched and of odd support.
At least T/16 of them have Z≥σ/2 for large T. For these,

    ln(g/rad(m)) ≥ (ln a)/2 + (ln k)/2 + σ/2 − 2 ln rad(m).

If ln k≥(ln a)/2 its contribution suffices, and otherwise
ln m≥(ln a)/2. Hence (5) gives (2). For w bounded choose each
divisor exponent at least (1−ε/2)e_p instead. The proportion
is bounded below in terms of w,ε, and ln rad(m)=o(ln m).
This yields paths of length ≥a^(1−ε) for a positive proportion
depending on w,ε, in place of the specific fraction 1/16.

## Verification scope

[Eleven Lean lemmas](ClosedChains.lean) include a proof for arbitrary sorted lists of dyadic weights,
the path comparison and local moment inequalities. [Axiom report](ClosedChains.log).
The [finite replay](check_closed_chains.py) checks 57,563 positive
dyadic deficits, 1,560 weighted divisor boxes, all five examples,
275 cyclotomic indices including 60 with moved copies, and 161 checks of the first-factor obstruction.
[Transcript](closed_chains.log). The layer argument, asymptotics
and finite inputs to LongStem are not formalised by these checks.
