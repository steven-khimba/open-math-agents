# The isolated square forces a unique prime partner and two small orders

Write a=v₂(n), b=v₃(n), E=a log 2+b log 3, L=log E,
Δ=log n−2E, with natural logs. Fix 0<δ<1/2. Consider a
sequence of unitary perfect numbers with E→∞ and

    Δ ≤ (1−δ)L.

The elementary coefficient and square exception in [BinaryLogGap](BinaryLogGap.md)
also follow from our earlier [MixedThree](MixedThree.md). The earlier
[paper draft, §5](../output/pdf/UnitarySums.tex) already counts both
binary layers, giving a stronger order test than the last section of
BinaryLogGap. We now use the ternary layer and count distinct prime
recipients by allowing digits larger than one in the prefix argument.

Eventually the following are necessary.

* a=ℓ² for a prime ℓ≡5 mod 9. Also b is prime, b≡3 mod 8.
  For each such a there is at most one possible b for large E.
* Set V=v₃((2^a+1)/(2^ℓ+1)+1) and W=v₂(3^b+5).
  Then 3^V and 2^W are both ≫ E^(1/2+δ).
* Write D=ord_ℓ(3)=ord_{ℓ²}(3), D'=ord_b(2). Then

      Δ ≥ L/2 + 3(2 log D + log D') − o(L),                      (1)
      min(D,D') = E^o(1).

In particular D²D'≤E^((1/2−δ)/3+o(1)). The order estimate uses
Matveev. No Vojta assumption enters. This does not exclude both
orders being small, or establish uniqueness of n above a pair.

## The other exponent

By [BinaryLogGap](BinaryLogGap.md) we have the stated a, odd b,
a log 2∼b log 3∼E/2 and T=Σ_{p>3} log Z_p=Δ+O(1), with Z_p
the part of p^f+1 coprime to 6 at f=v_p(n). A binary prime
q>3 dividing 2^a+1 is at least 2ℓ+1. Repetition would give
Z_q≫q² by [ThreeDispersion](ThreeDispersion.md), impossible.
Thus these primes are simple and disjoint from the ternary primes
q>3 dividing 3^b+1. One prime q₀ in the first binary layer
has Z_{q₀}≫ℓ, leaving at most (1/2−δ)L+O(1) for all other rows.
Here v₃(q₀+1)≤1 since v₃(ℓ−2)=1, and log q₀=O(L).

Each ternary q is 1 mod 3. Thus 3∤q^f+1 and Z_q is its odd part.
For positive i,j the odd part of q^(i+j)+1 is at least the product
of the odd parts of q^i+1 and q^j+1. Indeed
2(q^(i+j)+1)≥(q^i+1)(q^j+1) and the valuations at 2 on the right
sum to at least one more than v₂(q^(i+j)+1). Therefore the
ternary cost is at least log U(3,b) in [AllExponent](AllExponent.md).
Composite b would cost (1/2−o(1))log b, a contradiction.

For b prime all ternary q have order 2b for 3 and are simple
by size. Write F=(3^b+1)/4. Each q+1=2^t z has z=Z_q and
2^t≫E^(1/2+δ), by q≥2b+1 and the remaining budget.
Hence F≡±1 modulo 2^min(t). If b≡1 mod 4 the direct estimate
in AllExponent already costs log b−O(1). If b≡7 mod 8 then
F≡3 mod 8, impossible. Thus b≡3 mod 8, F≡−1 mod 8 and
W≥min(t)+2. The corresponding V bound follows from BinaryLogGap.

For fixed a the number

    b₀=1+Σ_{q>3, q|2^a+1} v₃(q+1)

is known. The other contributions to b are from primes outside
both sets, with total log height O(L) by [SparseNumbers (3)](SparseNumbers.md).
Hence b₀≤b≤b₀+O(L). Two different b in this interval give
v₂(3^b−3^b')=2+v₂(b−b')=O(log L) by lifting, contradicting
the W bounds. This proves uniqueness of the partner.

## Counting distinct prime recipients with larger digits

Use three groups of source primes, the factors of

    (2^ℓ+1)/3,    (2^(ℓ²)+1)/(2^ℓ+1),    (3^b+1)/4.

Omit q₀ from the first. In the binary groups write q+1=2^t 3^h z,
t≤2, and in the ternary group write q+1=2^(h+1) z. In each
case z=Z_q. The relation is

    c z s^h ≡ 1 mod d

where (s,d)=(3,ℓ),(3,ℓ²),(2,b) respectively, and c=2^(t−1)
in the binary groups, c=1 in the last. Let M=ord_d(s).
By BinaryLogGap both binary orders equal D<ℓ for large E.
In a given group let k be the number of distinct primes occurring
in the z. We claim

    k log L ≥ log M − o(L).                                      (2)

The claim is trivial for M≤L^8. Otherwise retain just primes
of height x=log q below U=M/L^4. In increasing order the next
height capped at U obeys

    x ≤ C L (L+S),                                                (3)

where S sums the earlier retained heights. This is the one-step
[Matveev prefix bound](SparseExponentPairs.md), with no correction
event inside the interval except a bounded one. Indeed the three
normalisations by the leading power have respective factors
(1+2^(−ℓ))·2/3, (1+2^(−ℓ²))/(1+2^(−ℓ)), and
(1+3^(−b))·3/4 when dividing by 2^(ℓ−1), 2^(ℓ²−ℓ), 3^(b−1).
Absorb the constants into the rational coefficient.
The middle correction is above U. The omitted q₀ may be processed
in advance at height O(L). The valuation at the starting base
remains negative as in SparseExponentPairs. In the last group the
numerators q+1 are prime to 3. All remaining reciprocal terms,
including the normalisation corrections, have sum O(E exp(−x)).
These facts give (3) also for the final cutoff.

There are O(L) retained primes, since each (c,z) determines h
uniquely below the cutoff and all z>1 cost at least log 5 each.
Take B=ceil(C L) and all sums Σ i_q x_q with digits 0≤i_q≤B.
Their gaps are O(L²) from zero to BΣx_q. In fact (3) places
each new translate within C L² of the preceding interval or
overlapping it. The final cutoff gives BΣx_q≥U−O(L²).

For each such sum retain just the integer product ∏ z_q^i_q
and the exponent of 2 in ∏ c_q^i_q. Equal records force equal
sums Σ i_q h_q modulo M, hence exactly since they are O(L²U)<M.
The sums of log(q+1) then differ by O(L²) at most, including
the factors 2 per occurrence. Replacing log(q+1) by log q also
costs O(L²). Thus each record covers an interval of length O(L²),
and at least M/L^O(1) records are necessary.

Let n_p count the copies of p in the retained z. The number of
records is at most O(L²+1)∏_{p:n_p>0}(1+B n_p).
Here Σ log(1+n_p)=o(L) since Σ n_p log p=O(L), and there
are O(L/log L) distinct primes by factorial growth. Use concavity
with Σ n_p=O(L). Taking logs proves (2). The same proof works
if k counts only primes in the retained prefix.

## Charging the recipients

By [OddSubsetReturns](OddSubsetReturns.md) with blocks ℓ and b,
min(D,D')=E^o(1). Otherwise both orders exceed E^α on a
subsequence for some α>0, and every seed is covered, contradicting
Δ=O(L). Discard the group or groups belonging to the smaller
order. We retain at most two groups and lose o(L) in the sum of
log orders.

For clarity apply the last section of OddSubsetReturns with size
parameter N=L/log L in place of its L. Its proof of the cost
inequality needs only T=O(N log N), nonseed height O(N log N)
and the multiplicity constraints of σ*(n)=2n. They all hold here.
Use just the retained prefixes as group zero. If n_{p,j} counts
the copies of p there from group j, each nonempty entry contributes
at least one to log₂(1+n_{p,j}). The two-block inequality gives

    T−log Z_{q₀} ≥ 3 log N Σ_{p,j} log₂(1+n_{p,j}) − o(L).

Indeed q₀ is a simple seed, so neither a charged recipient nor
a source in the selected groups. The discarded small, large and
high-multiplicity recipients have arbitrarily small total error
after the parameter limits in that proof. Since log N∼log L,
(2) gives (1).

[Finite checks](check_coupled_square.py) and [output](coupled_square.log)
exercise the partner congruences, bounded-digit gap estimate and
record collisions. The order and asymptotic estimates are written
arguments. [InverseDigits](InverseDigits.md) gives a separate pair
of finite bounds independent of the order cutoffs.

## A second small base with the prime-square congruence

There exists an integer m satisfying

    2 ≤ m ≤ L^((1/2−δ)/2+o(1)),   3∤m,   m^D ≡ 1 mod ℓ².         (4)

In particular 3 and m are multiplicatively independent and both
have (ℓ−1)-st power 1 modulo ℓ². This strengthens the necessary
condition even when D is small.

Use [PrimeReturn (5)](PrimeReturn.md) in the second layer up to
the full cutoff ℓ². Its number of primes is at least
(1−o(1))L/log L. Fix (1/2−δ)/2<γ<1. Suppose all their z
are at least L^γ. A z with a prime factor exceeding L³ already
costs 3 log L. For any other z, also assign each prime copy p in
it the cost log Z_p/f_p from its recipient. These recipients are
outside all three groups since the seeds are simple, and no more
than f_p copies are charged. For p≤L³ in the residual product,

    log Z_p ≥ f_p min(log p,γ log L) − err_p,     Σ err_p=o(L).

Indeed lifting gives (f_p−1)log p plus the log of the part of
p+1 coprime to 6, up to O(log(2f_p)). When that part is below
L^γ the further loss is at most O(log L) on O(L^γ(log L)^2)
possible p. The lifting errors sum to o(L) by the residual height
O(L), the factorial bound and concavity. Thus the assigned cost
for each such z is at least γ log L before summable errors.
Together the second-layer rows and recipients cost at least
(2γ−o(1))L, exceeding what remains after q₀.

Consequently some m=2^(t−1)z≤2L^γ satisfies m·3^h≡1 mod ℓ².
It cannot equal one by the pure-prime calculation in
[PrimeReturn](PrimeReturn.md) for odd half-order. Let γ decrease
to its threshold to obtain (4). In particular

    D ≫ L²/log L,

since all products 3^i m^j below ℓ² with i,j nonnegative are
distinct integers, inject into the subgroup generated by 3
modulo ℓ², and include the rectangle 3^i<ℓ and m^j<ℓ.

## A second small factor in the first layer

There is a prime q₁≠q₀ dividing (2^ℓ+1)/3 with

    q₁ ≤ E^(1−δ+o(1)),          ((q₁+1)/2)^(ℓ−1) ≢ 1 mod ℓ².

To see this let R be the product of the full powers outside the
seeds and 2,3. We have R=exp(T), since all seeds are simple and
their product is exactly the part of the two starting successors
coprime to 6. The unitary divisor R q₀ has positive deficiency
2R q₀−σ*(R q₀) divisible by Z_{q₀}, since Z_{q₀}|R. Its
missing log abundance is therefore at least Z_{q₀}/(2R q₀)≫1/R.
If Q is the smallest omitted seed, the missing log abundance
is O((1+L)/Q)+O(exp(−cE)) for some c>0. There are O(L) seeds
with z>1 and the rest lie on the three geometric sequences
2·3^h−1, 4·3^h−1 and 2^t−1. If no seed is omitted only the
exponential error remains, which is impossible. Thus Q≪LR.
Both other layers start at primes ≫E, so Q=q₁ is as claimed.

Finally (q₁+1)/2≡1 mod ℓ, but is strictly between 1 and ℓ².
Its (ℓ−1)-st power is not 1 modulo ℓ² by binomial expansion.
Since 3^(ℓ−1)≡1 mod ℓ², the same noncongruence holds after
removing the 3-part. This distinguishes the small first-layer
coefficient from every second-layer coefficient.
