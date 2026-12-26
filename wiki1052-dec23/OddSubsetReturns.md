# Odd exponents at 3: a simultaneous subset-product bound

Use natural logs. Let n be unitary perfect, a=v₂(n), b=v₃(n)
odd, E=a log 2+b log 3→∞, L=log E and Δ=log n−2E.
Assume 3∤a. The following result uses elementary arithmetic.
It is separate from the conditional estimates for even b.

For fixed 0≤β<α≤1 and fixed integer H≥1, use up to H blocks.
Each block has a source 2 or 3 and a divisor D of the
corresponding exponent a or b. At source 2 require ord_D(3)≥E^α,
at source 3 require ord_D(2)≥E^α. A prime q>3 dividing the
source power plus one belongs to a block if D divides the
half-order of that source modulo q. Suppose the combined log
weight of distinct source primes q>3 that cannot be assigned
to a block at their source is at most E^(β+o(1)), counting
the two sources separately. Then

    Δ ≥ ((2+1/H)(α−β)/log 2 − o(1)) L log L.                    (1)

[One more generation](#one-more-generation-giving-3-for-two-blocks) below improves 2+1/H to 2+min(1,2/H).
For example, if a,b are primes tending to infinity and both
opposite orders are at least E^α, take H=2, β=0. All the
relevant half-orders are full since a,b are prime and
2+1, 3+1 have no prime factor above 3. More generally one
large prime divisor per exponent suffices if the complementary
factors are ≤E^(β+o(1)) and those two prime divisors satisfy
the same opposite-order condition. Indeed a half-order
omitting the prime divides the complementary exponent, and
its quotient into that exponent is odd whenever such an omission
is possible. Thus the product of omitted primes at that source
is bounded by the shorter power plus one.

## The small remainder and the two directions

It suffices to work on a subsequence Δ≤C L log L. Write
f_p=v_p(n), Z_p for the part of p^f_p+1 coprime to 6 and
T=Σ_{p>3} log Z_p. The exact product identity gives
T=Δ+O(1): v₂(3^b+1)=2 and v₃(2^a+1)≤1 by lifting.

Call simple primes q>3 dividing 2^a+1 or 3^b+1 seeds.
They have just one source. The product R of all full powers
outside the seeds and 2,3 has log O(T+1). Indeed the
repeated p>3 cost a fixed fraction of their height in T
outside finitely many pairs (p,f_p), by the lifting bound

    log Z_p ≥ f_p log p−log(p+1)−log f_p

for odd exponents, and Z_p=(p^f_p+1)/2 for even ones.
Simple primes outside the seeds must be supplied by Z_p
products, so cost at most T together.

The seeds have total log weight E+O(T+1). In fact each source contributes
its own height up to O(T+1), by removing its 2,3 parts and
the repeated recipients. No prime dividing 2^a+1 is 7 mod 8
since 2 would have odd order there. Every q>3 dividing 3^b+1
is 1 mod 3: (3/q)=(−1/q) since b is odd and reciprocity
gives (q/3)=1. Thus the latter seeds cannot pay 3 and the
former pay at most two binary copies. There are o(E) prime
factors by the factorial bound. The required returns to 2
and 3 therefore imply a log 2∼b log 3∼E/2.

Assign every eligible seed to one suitable block. Move
ineligible seeds into R, now with log R≤E^(β+o(1)).
For the assigned seeds the congruence q≡1 mod 2D gives

    2^(t−1) Z_q 3^h ≡ 1 mod D   at source 2,    q+1=2^t 3^h Z_q,
    Z_q 2^(t−1) ≡ 1 mod D       at source 3,    q+1=2^t Z_q.

Here t≤2 at source 2. At source 3 there is no such constraint.

## How many different products are needed?

Sort all assigned seeds by increasing log q. In any prefix let
U be R times the product of the prefix. This is a unitary
divisor of n. The positive integer 2U−σ*(U) is at least one.
Consequently if q is the next seed,

    min(log q,a log 2,b log 3) ≤ log U+O(L).                                         (2)

Indeed the log of the remaining abundance product is at least
1/(2U) and at most O(E)/min(q,2^a,3^b). Both source heights are ∼E/2.

Keep the initial segment with log q≤Y=E^α/L³. Its total
log weight is ≥Y−E^(β+o(1)) by the truncated form of (2)
at the first omitted seed, or by the full weight if none
is omitted. Within each block, fixing Z_q and t at source
2, or Z_q alone at source 3, determines the other exponent
uniquely by the order bound since Y=o(E^α). Therefore each
Z_q occurs at most 2H times among the kept seeds. Since
Σ log Z_q≤T=O(L log L), factorial growth bounds their number
by O(L).

The subset sums of their log q have gaps at most E^(β+o(1))
between 0 and their total. Indeed each new weight is at most
the preceding total plus that error by (2), and inserting a
translate of the previous subset sums preserves the gap bound.

For each subset record the product of its Z_q within each
block, and the sum of t−1 within each source-2 block.
Equal records force equal sums of h within each source-2
block and equal sums of t−1 in source-3 blocks, by the
congruences: all those sums are O(LY)=o(E^α). The sums of
log q in equal records therefore differ by O(L), since the
logs of q+1 are recovered up to the number of terms times
log 2, and replacing q+1 by q costs O(1) per term.
The integer sums in the records have only (1+O(L))^H
possibilities. Covering the subset sums by the resulting
intervals enlarged by the gap bound proves that the number
of distinct vectors of products alone is at least

    exp((α−β−o(1))L).

Let n_{p,j} count copies of prime p among Z_q from the
kept seeds in block j, and n_p=Σ_j n_{p,j}. Counting all
possible divisors in each component gives

    Σ_p Σ_j log₂(1+n_{p,j}) ≥ (α−β−o(1)) L/log 2.                (3)

## What it costs to supply those products

Every recipient p with n_p>0 belongs to the original remainder
before moving ineligible seeds. It already has a supplier
outside 2,3 and cannot be a simple seed. Fix 0<γ<1 and
then large constants J,F. Keep recipients

    L^γ ≤ p ≤ L^J,       f_p≤F.

The discarded contribution to (3) is o(L)+O_{C,H,γ}(L/J+
L log(2F)/F). Indeed p<L^γ cost O_H(L^γ log L) even by
the crude exponent bound. For larger p the sum of f_p
is O_{C,γ}(L) by the remainder height bound. Above L^J
it is O_C(L/J), and for f_p>F use
Σ_j log₂(1+n_{p,j})≤H log₂(1+f_p).

Set l=γ log L and R_p=log Z_p/f_p. Among nonseed primes
above 3 up to L^(JF+1), we have

    log Z_p ≥ (f_p−1)log p + min(log p,l) − error_p,
    Σ error_p=o(L log L).

In fact the primes for which the part of p+1 coprime to 6
is below L^γ number O_{J,F}(L^γ(log L)²) by choosing that
part and the two valuations. Allow O_{J,F}(log L) loss on
each. Lifting costs at most log f_p in addition at each row.
These latter losses sum to o(L log L) by concavity, since
there are O_C(L) primes in the original remainder by the
factorial bound, with Σ f_p=O_C(L log L).

Count first the Z_q products of the kept seeds. Their log
weight includes ≥n_p l for each kept recipient p. Additionally
assign cost R_t to each occurrence of t in those products
and to **every** occurrence of t in Z_p for kept p.
The two groups are disjoint by source. At most f_t occurrences
are charged, and t cannot be a simple seed. Hence these
additional costs are covered by T outside the first products,
even when several rows share a recipient. For each kept p
the first group's n_p copies of p pay at least n_p l before
errors. The second group from p pays at least

    Σ_{t copies in Z_p} min(log t,l) ≥ min(log Z_p,l) ≥ l

before errors, since all its targets are ≤L^(JF+1).
The errors together cost o(L log L), using the multiplicity
cap f_t and counting a source error at most once more. Thus

    T ≥ l Σ_{kept p} (2 n_p+1) − o(L log L).

Finally (2n_p+1)≥(2+1/H) Σ_j log₂(1+n_{p,j}).
The first copy in each block contributes one unit to the
sum, and each later one at most log₂(3/2)<2/3. For n_p≤H
use the bound n_p, and beyond H use those smaller increments.
Now send J,F to infinity and γ to 1 from below. Equations
(3) and T=Δ+O(1) prove (1).

## One more generation, giving 3 for two blocks

In (1) the factor 2+1/H can be replaced by

    2+min(1,2/H).                                                (4)

Keep the same recipient set P of primes p in the indicated
size and exponent ranges with n_p>0. Call the copies in the kept
seed outputs group zero, and all copies in Z_p for p∈P group
one. Add group two, consisting of all copies in Z_t for each
distinct t reached by group one with t∉P and f_t≤F′. All three
groups are disjoint by source. None of their targets can be a
simple seed. Use the same error estimate with a larger fixed
polynomial cutoff covering all three groups.

After paying n_p l from group zero's own log weight and
n_p l from its assigned successor costs, we claim that group
one can be credited min(log t,2l) per copy rather than
min(log t,l). We allow o(L log L) total error plus O(T/F′).

* For t∉P with f=f_t≤F′, group two from t costs at least
  min(log Z_t,l) up to summable errors. Divide this by f
  for each group-one copy of t (at most f copies). With
  x=log t and y=(f−1)x+min(x,l), the cost per copy is
  at least [y+min(y,l)]/f≥min(x,2l) before errors.
* For t∉P with f_t>F′, the basic bound for R_t alone loses
  at most (log t)/F′ per copy plus the summable errors.
* For t∈P no new group is needed. There are at most f_t−n_t
  group-one copies of t, each short of log t by at most
  (log t−l)/f_t before errors. Their combined shortfall is
  at most log t−l. Group zero has unused direct log weight
  n_t(log t−l) at this prime, enough to cover it.

Each basic row error is used only a bounded number of times
in this argument since copy costs are divided by f_t.
Consequently Z_p in group one is credited at least
min(log Z_p,2l)≥min(f_p,2)l before errors. The resulting
price at p is at least (2n_p+min(n_p,2))l. This exceeds or
equals the entropy there times (4): for n_p≤H compare to
n_p, and for larger n_p each extra copy increases the maximum
possible entropy by at most log₂(3/2), while the price in
units of l increases by at least two. Let F′ tend to infinity
as well. This proves (4). In particular the prime example
gives Δ≥(3α/log 2−o(1))L log L.
