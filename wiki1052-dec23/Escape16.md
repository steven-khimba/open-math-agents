# A global bound for primes with no onward nonterminal payment

Let n be unitary perfect, a=ν₂(n), e_v=ν_v(n). An odd terminal
is a simple Mersenne prime of n, equivalently a prime having no
odd recipient. Put j_q=ν₂(e_q) and k_q=2^(j_q) for q dividing n.
Call a repeated odd prime q blocked if, for every odd prime r
dividing q^(k_q)+1, all odd primes dividing r^(e_r)+1 are
terminals or q itself. We count the empty case too.

The following uniform estimate needs **no dense progression**
assumption. The proof uses the all-roots sieve of [Order5](Order5.md)
and the arithmetic inputs of [Escape13](Escape13.md) and
[Escape14](Escape14.md), including the Schinzel–Tijdeman finiteness
theorem. No abc, Vojta or hypothesis on the number of Mersenne
primes is used. All logs except log₂ are natural.

Fix 0<γ<1/4. Let P=P_γ(n) be the maximum number of disjoint
pairs of terminal Mersenne indices (i,N) with N≥2^(γi).
For some absolute c₀>0 and every Y≥3,

    Σ_(blocked q≥Y) 1/q ≪_γ (log Y)^(−c₀) + P/Y.                 (1)

More precisely, apart from a subset satisfying the first term
alone, the blocked q can be assigned mutually disjoint such
pairs with i≥q exp(−2√(log q)). Consequently

    Σ_(blocked q) 1/q ≤ log log(3+P)+O_γ(1),
    P ≪_γ log(a+3)/log log(a+10).                               (2)

The use of P distinguishes a large binary exponent from actual
availability of both small and very large Mersenne indices.

## Consequence for escaping abundance

Suppose the odd log abundance from full powers at least T is
at least δ>0 as T grows. Fix 1≤b<exp δ and 0<η<1/10.
In one band [X,2X) with X≥T^b, consider all repeated q≤X^η
receiving at least X^(1−η) simple payments there, for which
there are odd primes r,s with

    r | q^(k_q)+1,     s | r^(e_r)+1,     s≠q,     s nonterminal.

The reciprocal sum of these q is at least

    log(log T / log(3+P)) − O_(δ,b,η,γ)(1).                      (3)

Indeed apply the unconditional [band selection in OrderTail](OrderTail.md#selection-of-the-band)
with κ sufficiently small that 2κ≤η, then subtract (2).
For each q one may choose the first simple supplier p distinct
from r,s by omitting at most two choices. Thus these are actual
paths of three edges p→q→r→s on distinct odd vertices, and s
has at least one further odd recipient, which may be an earlier
vertex. Different paths need not be disjoint.

In particular bounded reciprocal sum of such q in every candidate
band forces P≥T^c for some fixed c>0 and hence a≥exp(T^c)
after reducing c. If instead log log(a+3)=o(log T), (3)
diverges. This implication also holds when P=T^o(1) with
no size bound on a.

## Small dyadic labels give a summable exception

Work in [W,2W), with h=log W large. For distinct blocked primes
q the sets of r≡1 mod 4 dividing q^(k_q)+1 are disjoint. In fact
a shared r could pay only terminals because both q are repeated.
All its odd output factors would be distinct Mersenne primes,
so [UnitExponent](UnitExponent.md) gives e_r=1. The unitary
identity forbids two distinct suppliers at such a prime.

First consider j_q≤h^0.1. Use targets r≡1 modulo 2^(j_q+1)
for j_q≥1, and r≡1 modulo four for j_q=0, in the range

    exp(h^0.2) ≤ r ≤ exp(h^0.8).

By disjointness at most exp(h^0.8) blocked q have any such hit.
For each fixed j in range use the [all-roots sieve](Order5.md#the-sieve-with-every-root)
with M=1, B=1 and ρ=3/4. The weighted target sum Σ 2^j/r
is (0.6+o(1))log h for j≥1 and (0.3+o(1))log h at zero by
the uniform progression estimate of Order5. Its range applies
because h^0.1 is below (h^0.2)^0.75. The count of primes missing
all hits, summed over these j, is therefore O(W/h^1.19).
The extra restriction at j=0 avoids any assumption about
repeated suppliers congruent to three modulo four.

For larger labels discard q with c=ν₂(q²−1)−1>h^0.1/4.
These lie in two residue classes modulo 2^floor(h^0.1/4),
so their count is O(W exp(−Ω(h^0.1))). Now j=j_q>2c+6.

## Charging two private indices

Put k=2^j. Suppose q remains. By the
[sole-return exclusion](Escape13.md#a-return-to-q-cannot-be-the-only-odd-output),
valid here since q grows and j>2c+6, every r dividing q^k+1
with r odd pays at least one terminal. Thus f=e_r is odd.
As in Escape14, r+1 divides r^f+1 and has a terminal factor,
since its odd part cannot be a pure q-power. The terminal
indices among all these full outputs are private to q. Indeed
the r are 1 modulo four so cannot be shared between blocked q,
and a terminal has just one supplier.

Let i be the least of these indices. Discard q with
i≤W exp(−√h), costing at most W exp(−√h) by privacy.
We then have i≥q exp(−2√(log q)) and c+log q=o(i).
Here and below the little-oh estimates are uniform as W grows.

The quadratic calculation of Escape14 gives the sharper threshold

    i < 2j+2c.                                                    (4)

Indeed if not, all terminal products in r+1 are ±1 modulo
2^(2j+2c). Repeating that calculation with this modulus,
the sign is positive since q raised to the returning exponent
must be 1 modulo 2^j up to sign, forcing an even exponent.
The expansion variable x=q^(2^(j−c))−1 has ν₂(x)=j. Cubic
terms still vanish since 3j>2j+2c. Reduction modulo 2^(2j)
therefore gives the same exact linear equality A=C/4 there,
where C=2^c. The positive quadratic coefficient is at most
3C²/8<2^(2c), impossible modulo 2^(2j+2c). This proves (4).

Set m=min(i,j), F=2^(m−c). Then m≥i/2−c and F≤k.
Every r paying q has

    r^(q−1) ≡ 1 modulo q^F.

This is [Escape14's order argument](Escape14.md#the-terminal-only-children-cannot-all-be-omitted)
with i in place of its index cutoff. The terminal factors are
±1 modulo 2^i, so every positive q valuation in r+1 or r^f+1
is divisible by F. If q misses r+1 but divides r^f+1,
UnitExponent forces every prime divisor ℓ of f to have
2ℓ=ord_q(r), so q does not divide f and the congruence follows.
These assertions are vacuous if no r pays q. In particular we
have no need to estimate the frequency of terminal-only rows
by the digit test.

Let R be the product of the r paying terminals only. All occur
once by UnitExponent. Raising the factorisation of q^k+1 to
q−1 gives (2R)^(q−1)≡1 modulo q^F. Thus

    log₂(2R) ≥ F log₂ q/(q−1) ≥ 2^((1/2−o(1))i).

On the other hand log₂ R is at most the sum of indices at the
terminal children of R plus their number, by expanding r+1.
If N is the largest of these indices then log₂ R≤N(N+1)/2+N.
Thus N≥2^((1/4−o(1))i), proving the simultaneous pair charge.

Summing the discarded counts divided by W over W=Y·2^l,
l≥0, gives O((log Y)^(−0.19)). A bounded initial range can
be discarded at constant cost depending on γ. The charged
primes contribute at most P/Y. This proves (1). For (2) take
Y=max(3,P) and apply Mertens below Y. Every terminal index N
contributes N copies to 2, so N≤a+1 and each small index
i≤γ^(−1)log₂(a+1) is prime. The prime counting upper bound
gives (2).

## Global form without selecting a band

For M≥3 let U(M) be the reciprocal sum of **unblocked** q
receiving at least M different simple payments anywhere.
Set B=log(3+P) exp U(M). For B≤log M the odd abundance tail
satisfies

    A(M) ≪_γ (B/log M)(1+log(log M/B)).

Apply [CommonSupply's global bound](CommonSupply.md#a-global-bound-using-only-primes-with-many-distinct-suppliers)
with its exponential harmonic parameter at most C_γ B by (2).
If C_γ B exceeds log M the claimed inequality follows from
A(M)≤log 2 with an enlarged constant. The remaining range
uses monotonicity of x(1+log(1/x)) on (0,1].

This is a restriction on escaping abundance. No estimate here
bounds P independently of n or limits unblocked paths in general.

## Requiring many more private indices in each group

In all the preceding estimates P may be replaced by the maximum
number of disjoint **sets** of actual terminal indices with minimum
i, maximum N≥2^(γi) and cardinality at least

    (1−ε) log i / log φ,       φ=(1+√5)/2,

for any fixed 0<ε<1. The implicit constants may then depend
on ε as well. In particular P in this stronger sense satisfies

    (1−ε) log(P!) / log φ ≤ total number of terminals in n.

For the proof use each charged q's entire set of terminal indices
at the r. If every r occurs simply in n, the bounded-multiplicity
proof of [Escape15](Escape15.md#controlling-repeated-copies)
applies with B=1. It only uses the representation of r+1 and
j≥q^(1−o(1))/3. Hence there are ≫ j/log(2j) indices, sufficient
since i≤2j+2c. This includes the case where no r pays q.

Otherwise pick one repeated r. It must pay q, by UnitExponent.
In the binary-log notation W=log₂ log₂ r and L=log₂ e_r of
[Escape15](Escape15.md#every-repeated-child-has-a-separate-cost),
the return is divisible in multiplicity by F=2^(m−c), giving

    W+L ≥ m−c+log₂ log₂ q ≥ (1/2−o(1))i.

Write l for its terminal count. We can suppose l≤3 log₂ i.
The first prefix estimate there gives W+L≪(l+1)W, since
W≥log₂ j≥log₂ i−O(1) and log q=o(i). Thus W≫i/log i.
The second prefix estimate gives W≪φ^l log W by exactly
the same two-coordinate comparison, since log₂(l+1)=O(log W).
This proves l≥(1−o(1)) log i/log φ. Discarding finitely many
initial bands gives the stated strengthening. The factorial
inequality follows because the P distinct minima, sorted in
increasing order, are at least 1,…,P.
