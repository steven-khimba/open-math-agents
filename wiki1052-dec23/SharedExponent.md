# Large common exponent divisors force many split primes

Let n be unitary perfect. Write X_v=v^e_v for the full power of
each prime in n. A prime is split if at least two different rows
X_v+1 supply it, including the row at two. Use the sets S,T,R
and integers Z,W from [DiffuseBranches](DiffuseBranches.md#the-exact-accounting).
In particular S consists of primes dividing 2^a+1, where a=ν₂(n),
T contains the other odd primes, and R consists of those in T
receiving no copies from S. Logs are binary.

Fix C>0, δ≥0, 0<α≤1 and an odd prime power d=r^j tending
to infinity. Set L=log d. Suppose ord_d(2)≥d^α. For an odd
nonseed x with d|e_x and e_x odd, use the primitive factor

    A_x = (x^d+1)/(c(x^(d/r)+1)),     c=r if r|x+1, else 1.

Define the following quantity using the actual recipients.

    E_x = Σ_{q^f || A_x, q in R} (f/e_q) log oddpart(q^e_q+1)
          + Σ_{q^f || A_x, q outside R} f log q.

Let M be the number of such x with log x≤C L^δ and E_x≤C L.
Then for every fixed κ>C(1+δ)/α and κ>1,

    M ≤ L^(κ−1+o(1)).

If M≥1, the number of distinct split primes at most 2L^κ
is at least (log L)^λ for every fixed 1<λ<κ/(κ−1) and
all sufficiently large d. In particular with a bounded number
of split primes no such x exists for large d. More quantitatively
if at most k odd primes split, then for every eligible x with
log x≤C L^δ,

    E_x ≫_{C,δ,α,k} (L/log L)^(1+1/(k+1)).

These are restrictions on individual prime powers dividing the
exponents, with no density assumption. They adapt the terminal
count of [TerminalPacking](TerminalPacking.md) to odd source
powers and allow arbitrarily many such sources at the same d.

## Accounting for shared recipients

The sum of E_x over all pairs (x,d) under consideration,
even with different d, is at most log(ZW). Indeed the primitive
factors for fixed x come from distinct cyclotomic indices dividing
e_x. Outside R the selected copies divide Z. Inside R the
incoming multiplicities sum to at most e_q,
so the total charge there is at most log W. By the
[convexity estimate](PrimeExponentCost.md#paying-for-every-copy),

    Σ_{q^f || A_x} f log oddpart(q+1) ≤ E_x.

Every prime in A_x has order 2d for x by the lifting argument in
[PrimePowerSieve](PrimePowerSieve.md#factors-and-intermediate-products).
For repeated q the per-copy charge is at least (log q)/2,
using oddpart(q^e_q+1)≥q^(e_q/2). Thus every q with
log q>2L⁴ in a row of cost E_x≤L⁴ is simple in n.

## Many small odd parts

Take a row with E_x≤L⁴. Fix 0<β<α. There are at least

    ((α−β)/(1+δ)−o(1)) L/log L

distinct simple q in A_x with d^β≤log q<d^α. To prove this,
use the intermediate products in PrimePowerSieve, with initial
height bound O(L⁴+L+log x) and growth factor
G=1+O(L log x). The proof there applies with the larger initial
bound because its logarithm is still O(log L). Below d^β the
total of all processed heights is O(L⁵ d^β). Indeed the copies
with oddpart(q+1)>1 number at most L⁴, while those with odd
part one have q=2^t−1 and 2^(t−1)≡1 modulo d. Since
t≤d^β+1<ord_d(2), this is impossible. The single correction
event adds at most d^β. The final cutoff exceeds d^α.
Reaching d^α from this initial sum takes at least the displayed
number of events, allowing one correction, since
log G≤(1+δ)log L+O(1). The selected primes are simple by the
per-copy bound above.

For q in the interval write q+1=2^t u with u odd. Then
2^(t−1)u≡1 modulo d and 1≤t≤ord_d(2). Equal u force equal
t and hence equal q. The selected primes are distinct even
across different x, since they are simple in n. Thus all the
selected u are distinct. If E_x≤C L, choose β sufficiently
small so κ(α−β)/(1+δ)>C. At least a constant times L/log L
of these u are at most L^κ in each row, since the others cost
more than κ log L each. Counting the available integers gives
the bound on M. If C(1+δ)<α, the factorial bound on the product
of the selected distinct u already excludes even one such row,
by taking β sufficiently small and using Stirling’s formula.

## From small odd parts to split primes

For each selected u supported entirely on split primes, retain u.
Otherwise follow an unsplit odd child of q and continue choosing
unsplit odd children until none remains. The full powers strictly
decrease, since a sole supplier must provide the entire power.
The first child has full power at most u. Use the terminal
successor X_v+1, which is at most 2u and supported on two and
split primes. These paths cannot meet by uniqueness of suppliers,
since their roots are distinct and larger than every later power.
Consequently the integers obtained are distinct within each of
the two types.

If at most k odd primes split, at most 2(2+Y)^(k+1) selected
rows have log u≤Y by counting exponent vectors. Choosing Y a
small constant times (L/log L)^(1/(k+1)) gives the quantitative
lower bound for E_x. The case E_x>L⁴ is automatic.

For the growing split count suppose there are fewer than
(log L)^λ split primes up to 2L^κ. Include two in this list.
Choose 1−1/λ<σ<1/κ. The number of integers up to 2L^κ
supported on this list is bounded by

    (2L^κ)^σ ∏_p (1−p^(−σ))^(−1) = L^(κσ+o(1)).

Indeed the log of the product is O_σ((log L)^(λ(1−σ)))
by comparison with the sum over the first integers. Even
allowing both types this is o(L/log L), contradicting the
number of small u from one row.

## A bound across all large prime-power divisors

For fixed k,α,C,δ use all pairs (x,d) meeting the order and
base conditions above with d above the uniform threshold. Then

    Σ_{x,d} (log d / log log d)^(1+1/(k+1)) ≪ log(ZW).

For example any fixed odd prime r satisfies ord_{r^j}(2) ≫_r r^j
by lifting from ord_r(2). Thus for a fixed base x with r^J|e_x
and J large, every index j between ceil(J/2) and J qualifies
with α=1/2. These indices alone give a lower bound of order
J (J/log J)^(1+1/(k+1)) on log(ZW). For bounded ν₂(x±1)
the separate quadratic estimate in [CyclotomicMixed](CyclotomicMixed.md)
can be stronger here. The advantage of the present result is
for large primes r with j=1 and for bases with unbounded
ν₂(x±1).

The argument has no bound on the number of split primes in a
general solution and leaves small orders and large E_x possible.
Finite checks covered 4,663 order comparisons and the aggregate
accounting on the five known unitary perfect numbers.
