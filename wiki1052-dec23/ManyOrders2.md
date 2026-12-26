# Abundance across many moving suppliers forces prime factors in their exponents

Use natural logs. Fix 0<ε<1/2 and take T sufficiently large.
Allow J≥1 distinct prime bases b with arbitrary positive integer
exponents e_b, subject only to log b≤(log T)^(1/2−ε). Put

    L=log log T,     E=∏_b e_b,      A(E)=Σ_{r prime, r|E} 1/r,
    W=Σ_{p≥T prime dividing some b^e_b+1} 1/p.

Count p once even when several suppliers pay it. Uniformly,

    W ≪_ε [1+(exp A(E)−1)(log L)(log L+log J)]/L.                (1)

Thus for J≤L^C with any fixed C, if W≥δ>0, the union of the
prime factors of the exponents satisfies

    A(E) ≥ log L − 2 log log L − O_{ε,δ,C}(1).

For a single supplier write e=e_b and

    F=b^e+1,      d_p=ord_p(b)/2,      H_p=ν_p(F) log p / log b

for odd primes p|F. If W≥δ>0 then

    max H_p + Σ H_p²/d_p ≪_{ε,δ} e (log L)²/L.                  (2)

In particular, for unitary perfect n with a=ν₂(n), if a positive
amount of reciprocal mass escapes through the simple prime factors
of 2^a+1, the largest input on that row is o(a) and the entire
quadratic term in [LocalScale2](LocalScale2.md) is o(a). This uses
no size bound on n. The same holds for any other eligible supplier
with e its actual exponent. A positive contribution to the log
abundance from recipients with base above T is enough since log(1+1/p)≤1/p.
The bound counts even recipients of multiplicity greater than one
in W, and the dispersion conclusion includes the small recipients.

[AbundanceTail2](AbundanceTail2.md) and [DirectOrderCost](DirectOrderCost.md)
already force many prime divisors of the exponent. Their number
alone gives no divergence of their reciprocal sum. The two
ingredients here are a summable exception for small factors of
p−1 missed by the order, and a weighted sum over the larger
factors which are present. No novelty or formal verification
claim is made.

## Small prime factors missed by the order

Use bands X≤p<2X for X=T·2^j with j≥0. Write

    y=log X,       h=log y,       z=y^(ε/4).

Except for primes p of reciprocal sum O_ε(1/L) across all bands,
every prime ℓ in (J h³,z] dividing p−1 also divides ord_p(b)
for every selected b.

Indeed if ℓ divides p−1 but misses the order, then b is an ℓ-th
power modulo p. Thus p splits completely in the splitting field
K_ℓ=ℚ(ζ_ℓ,b^(1/ℓ)), since p is unramified and all roots of
x^ℓ−b are then rational modulo p. Here p exceeds both b and ℓ.
The degree is ℓ(ℓ−1) because at a prime above b in the cyclotomic
field, b has valuation either 1 or ℓ−1, coprime to ℓ. Thus the
extension by its ℓ-th root has ramification index ℓ. Also
log |disc K_ℓ|≪ ℓ² log(ℓ b) by the tower discriminant formula,
using the discriminants ℓ^(ℓ−2) of the cyclotomic field in absolute
value and ℓ^ℓ b^(ℓ−1) of the power polynomial in absolute value
as a bound on the relative discriminant ideal via divisibility.

Apply the unconditional [Lagarias–Odlyzko theorem 1.3, equations
(1.6)–(1.7)](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko-dyslexic.pdf#page=5)
to the identity conjugacy class at 2X. Its size condition follows
from ℓ⁶(log(ℓ b))²≪_ε y^(1−ε/2) uniformly here. The possible exceptional
zero contributes at most another main term. Thus the count is

    ≪ X/(ℓ(ℓ−1)y) + X exp(−c y^(1/2−ε/4)).

Sum over all bases and J h³<ℓ≤z, then divide by X. The cost is
O_ε(1/(yh³)) per band, summable to O_ε(1/L²), since
J≤exp(y^(1/2−ε)). For each p counted in W this implies every
such ℓ dividing p−1 divides E, since ord_p(b)|2e_b for a supplier
b and ℓ is odd.

## Large factors carried by the order

Again outside a total reciprocal cost O_ε(1/L), each p in the band
counted in W satisfies

    Σ_{r|E, r|p−1, z<r≤X^(1−1/h²)} log r ≥ y/5,                 (3)

with r prime. Here are the deletions.

* If ord_p(b)≤X^(1/3), then p divides the product of b^i−1 for
  1≤i≤X^(1/3). Its log is O(X^(2/3) log b). Summing over
  J≤exp(y^(1/2−ε)) bases still gives a summable loss.
* The total over primes p in the band of the logarithm contributed
  to p−1 by first copies at r≤z and by all copies beyond the first
  is O(X log z /y). For prime powers r^j≤√X use
  [Brun–Titchmarsh as in WindowLoss](WindowLoss.md#large-factors-of-a-shifted-prime)
  to bound each count by O(X/(φ(r^j)y)), then use the Mertens
  estimate for the first copies and convergence for j≥2. For
  r^j>√X and j≥2 use O(X/r^j) and
  Σ_{r^j>√X,j≥2}(log r)/r^j ≪ X^(−1/8), by retaining a factor
  (r^j)^(−1/4) and summing the remaining convergent series.
  Discarding contributions above y/10 per p costs O(h/y²)
  in reciprocal weight.
* A prime r>X^(1−1/h²) dividing p−1 gives p=mr+1 with
  m≤2X^(1/h²). The two-prime upper sieve of
  [WindowLoss](WindowLoss.md#large-factors-of-a-shifted-prime)
  applies with either sign, since the local counts are unchanged.
  For each even m it gives O(X/(φ(m)y²)+√X) choices, and odd m
  is impossible. By Σ_{m≤u}1/φ(m)≪1+log u the reciprocal loss
  is O(1/(yh²)).

These losses sum as stated. The remaining order has log at least
y/3, and after the deletions at least y/3−y/10>y/5 comes from
first copies of primes in (3).

## Sieve at each larger divisor and summation

Fix r in (3), set u=log r and Y=X/r. Count p=rm+1 with m≤2Y.
For every odd prime ℓ≤Y^(1/100), except r, forbid the residue
making rm+1 divisible by ℓ. For J h³<ℓ≤z not dividing E, forbid
also m≡0 mod ℓ by the small-factor conclusion. This interval
lies below the sieve limit since y−u≥y/h². The elementary
[two-residue upper sieve](../uniform1052/Suppliers.md#obtaining-the-medium-prime-factors)
and Mertens give the bound

    ≪ Y/(y−u) · (log h+log J)/h · exp A_{<r}(E),

where A_{<r} counts only primes smaller than r. Indeed the
additional product for a second residue is bounded by the
product of 1−1/ℓ, which over the entire interval is O_ε((log h+log J)/h)
even when the interval is empty. Omitting ℓ|E costs at most
a constant times exp A_{<r}(E) since
z<r. Omitting r in the baseline costs a bounded factor. The sieve
error O(Y^(1/2)) is absorbed since log Y≥y/h².

By (3), summing 5u/y times the count divided by X is an upper
bound for the surviving reciprocal weight. For each fixed r the
sum of the remaining band factors satisfies

    Σ_{y≥log T, y−u≥y/h²} u/[y(y−u)] · (log h+log J)/h
        ≪ (log L)(log L+log J)/L.                                           (4)

The y values have fixed spacing log 2. For y≥2u the factor
u/[y(y−u)]≤2u/y² sums to O(1) and (log h+log J)/h≤(log L+log J)/L.
On u<y<2u one has h=log u+O(1) and
y−u≥u/(log(2u))². Thus the sum of 1/(y−u) is
O(1+log log u). Multiplying by (log h+log J)/h gives (4), since
log u≥L−log 2 on this part and both (log x)²/x and (log x)/x eventually decrease.

Finally, in increasing order of the primes r|E,

    Σ exp A_{<r}(E)/r ≤ exp A(E)−1

by telescoping and exp(1/r)−1≥1/r. This proves (1).

## Translating to all order layers

For a single supplier write e=2^v m with m odd. Each d_p=2^v t for t|m, and the
initial p-power at index d_p divides Φ_(2d_p)(b), since no
lower index of b^j−1 contains p. Its later increase in log
weight is ν_p(e/d_p) log p / log b by lifting. The total of these
increases is at most log e / log b since the primes are distinct.

Write H'_p for the initial log weight. For d=2^v t the sum of
H'_p with d_p=d is at most φ(2d) + O(1) by Möbius
inversion, with normalised error bounded by
Σ_{j≥1} −log(1−2^(−j))/log 2.
In particular this is O(φ(2d)), and φ(2d)=2^v φ(t)≤2^v φ(m).
For the quadratic sum use

    Σ_{t|m} φ(2·2^v t)²/(2^v t)
       = e ∏_{r^j || m} (1−1/r+1/r^(j+1))
       ≪ e exp(−A(e)).

The identity follows by summing φ(r^i)²/r^i over 0≤i≤j,
and the estimate by convergence of Σ 1/r². Thus both max H'_p
and Σ(H'_p)²/d_p are O(e exp(−A(e))). The lifts cost
O(1+log² e) using (x+y)²≤2x²+2y². This is absorbed by the same
bound since exp(A(e))≪log(2e) by Mertens. This proves (2)
on applying (1).

## A single band sending many copies to divisors of the exponents

Now let the suppliers be rows of a unitary perfect n, using their
actual exponents, and let W₁ count in W only the p occurring
exactly once in n. Fix 0<η<1. Use the same bands and parameters
as before. Let R_X consist of the primes counted in W₁ in this
band after the small-factor and large-factor deletions above.
Define

    N_ℓ(X)=min_{s=±1} #{p in R_X with ℓ|p+s},
    B_X=Σ 1/ℓ   over primes J h³<ℓ≤z with ℓ|E and N_ℓ(X)>X^(1−η).

One has the simultaneous bound

    W₁ ≪_{ε,η} 1/L
         + A(E) sup_X [exp(B_X) (log h)(log h+log J)/h].         (5)

In particular suppose the only supplier is 2 and W₁≥δ>0. Either
A(a)≥√L or **in one band** one has

    B_X ≥ (log h)/2 − 2 log log h − O_{ε,η,δ}(1).

These primes ℓ all divide a. Each receives more than X^(1−η)
distinct payments from simple binary seeds of that band, hence is
a split prime of n with exponent greater than X^(1−η). In the
same band more than X^(1−η) other simple binary seeds satisfy
ℓ|ord_p(2), by the small-factor deletion. Thus the
exponent divisors in the conclusion are themselves heavily supplied
at one common scale. There is no assumption on v₂(a).

To prove (5), remove from R_X all p hitting any
ℓ in (J h³,z] with ℓ|E but N_ℓ(X)≤X^(1−η) through the sign
attaining the minimum, choosing just one sign in case of ties.
At most z X^(1−η) primes are removed, summably negligible. The
sieve on m now forbids a second residue for each of these ℓ,
the class rm+1≡−s mod ℓ for its chosen sign s. For ℓ∤E keep the previous second
residue rm+1≡1 mod ℓ. These are always different from the first
residue rm+1≡0 mod ℓ. Thus the same sieve gives the previous
bound with exp B_X in place of exp A_{<r}(E). Pull out the
supremum in (5) and use

    Σ_{y≥log T, y−u≥y/h²} u/[y(y−u) log h] ≪ 1

for each r. This is the same split at 2u as in (4). The remaining
sum is A(E), proving (5). For one supplier and A(a)<√L,
a band attaining at least half the required supremum satisfies
exp B_X ≫ h/(√L (log h)²) ≥ √h/(log h)², giving the assertion.

## Arithmetic checks

For e=2^v m with 0≤v≤6 and every odd m below 1000, exact rational
arithmetic verified all 3,500 quadratic layer identities above.
For the first eleven prime bases b and odd primes p<3500 distinct
from b, all 1,079 cases with an odd prime ℓ dividing p−1 and
missing ord_p(b) satisfied b^((p−1)/ℓ)≡1 mod p. These controls
do not certify the asymptotic sieve or Chebotarev argument.

## Limits

The estimate does not prevent E having a very large harmonic sum
of prime divisors, or abundance escaping through suppliers beyond
the stated range. Nor does it require positive mass
to escape through the binary row. Uniform finiteness remains open.
