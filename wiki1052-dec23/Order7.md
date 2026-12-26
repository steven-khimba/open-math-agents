# An additive size charge for escaping abundance and for the exponents

Let n be unitary perfect, a=ν₂(n)>0, X_p=p^{e_p} with e_p=ν_p(n).
For odd p put H_p=log₂ X_p, t_p=ν₂(X_p+1) and h_p=(X_p+1)/2^{t_p}.
Call p simple if e_p=1. The seeds are the odd primes dividing
Y=2^a+1. Write τ for the divisor count. Logarithms in the size
accounting are binary. The abundance uses natural logarithms,

    A(T) = Σ_{p odd, X_p≥T} ln(1+1/X_p).

This extends the additive estimate of [Order6](Order6.md) across
all scales. It uses no abc or geometric input. It is a written
argument. The estimate does not give an upper bound on n.

## Result

Fix 0<κ<1/10. For each odd prime r of n put f_r=ν_r(Y).
For m_r=e_r−f_r>0 define the cost of one incoming odd copy by

    w_r = log₂ r                             if r is a seed,
          (log₂ h_r)/e_r                     otherwise.

Terms with m_r=0 never appear on odd payment edges. At each simple
p≥T collect the copies it pays to primes

    5≤r≤p^κ,             e_r ≥ p^(1−2κ).

Let W_p be the positive part of their total cost, using w_r per
copy, minus t_p if p is a seed. In other words take the positive
part **after** the subtraction. Put W=Σ W_p. These payments
include possible shared recipients of the trees in Order5, each
charged by its actual incoming copies. Then for all large T

    max(T,W) ≫_κ T^{exp A(T)}.                                     (1)

In particular a tail A(T)≥δ>0 forces W≫_κ T^{exp δ} for large T.
There is no loss in the exponent at this endpoint.

Let M be the number of simple Mersenne primes outside the seed set.
There are absolute coefficients c(e) for even e≥2 with
c(e)≥1/4 and c(e)≥1−O(1/log₂(2e)) such that

    log₂(n/8^a) ≥ W + Σ_{p odd,e_p even} c(e_p) H_p
                     + (1/6) Σ_{p odd,e_p≥3 odd} τ(e_p)
                     − M/2 − O(1+[ν₂(a)=1]√a/log₂(2a)).            (2)

The coefficients can be chosen independently of n and T. All
three positive terms are simultaneous, including when many of
the relevant rows are seeds or have common recipients.

Since the Mersenne indices are distinct primes with sum ≤a+1,

    M/2 ≤ (1+o(1)) √(a/ln a).                                     (3)

Indeed the sum of the first M primes is asymptotic to
M² ln M/2, by the prime number theorem. Thus if A(T)≥δ>0,
either log₂(n/8^a) ≫_κ T^{exp δ}, or
a/ln a ≫_κ T^{2 exp δ}. More precisely, if the positive part
of log₂(n/8^a) is o(T^{exp δ}), then M≫_κ T^{exp δ}.
Indeed the proof charges the singleton correction to a
subset of those M primes.

Outside O(A^(5/6)/ln A) integers a∈[A,2A], one can replace
the loss M/2 by M/4 if ν₂(a)≠1, or by M/3 if ν₂(a)=1.
This version uses τ(e_p)/12 instead of τ(e_p)/6 and an
O(√a/log₂ a) error for both cases.

## Endpoint from a variable sieve threshold

On [X,2X) with X≥T, call a target r≤X^κ heavy if
e_r≥(2X)^(1−2κ). At most O(X^(1−κ)) simple primes pay
any nonheavy odd target in this range. Indeed each such target
can receive at most e_r copies in total by the unitary identity.

Choose 4≤y≤κ ln X. Among the remaining simple primes, those
avoiding all odd r in [exp y,X^κ] as factors of p+1 number

    ≪_κ X y/(ln X)².

For this use the [two-class upper sieve](../uniform1052/Suppliers.md#obtaining-the-medium-prime-factors)
at small odd primes, forbidding zero and also −1 on the
given interval. If κ exceeds the absolute sieve cutoff exponent,
use just the part up to that cutoff, or use the ordinary prime
count when y exceeds the log cutoff. Mertens gives the displayed
bound. Every other remaining p has W_p≫y. Indeed
w_r≥log₂ r−log₂(r+1)/e_r on a nonseed target and t_p≤2
at any seed. Consequently the simple reciprocal weight here is

    ≪_κ X^(−κ) + y/(ln X)² + W/(X y).

For X≥W take y=max(4,(ln X)√(W/X)), or simply use the ordinary
prime bound if this exceeds κ ln X. This gives

    ≪_κ 1/(ln X)² + √(W/X)/ln X.                                (4)

Let U=max(T,W). Summing (4) over X=U·2^j gives O_κ(1/ln U).
Above T, powers of exponent ≥2 contribute O(1/√T) by separating
bases at √T. Bound simple primes in [T,U) by Mertens to get

    A(T) ≤ ln(ln U/ln T) + O_κ(1/ln T).

Since A(T)≤ln 2, this implies ln U≥exp(A(T)) ln T−O_κ(1),
proving (1).

For example, if the least odd full power is T→∞, the last
window in [RefinedWindow](RefinedWindow.md) gives
A(T^2.163)≥0.0004−ln(1+2^(−a)). Also a≫ln T by the
binary identity or just the number of powers needed for
abundance. Applying (1) at T^2.163 and using monotonicity of W,

    W(T) ≫_κ T^{2.163 exp(0.0004)}.

The exponent b=2.163 exp(0.0004) exceeds 2.16386. In particular
if log₂(n/8^a)≤o(T^b), (2) forces M≫T^b and hence
a≫T^(2b) ln T. This example uses the additional prime-distribution
inputs of RefinedWindow.

## Allocate the cost to the supplier

Put V=∏_{r seed} X_r/Y, with the division by Y performed once
after multiplication. By the [exact size identity](ScaleDensity.md#exact-size-identity-and-a-growth-alternative),

    log₂(n/8^a) ≥ log₂ V + Σ_{r odd nonseed} log₂ h_r − Σ_{p seed} t_p.

Each odd column receives exactly m_r copies from odd suppliers.
Hence the right side is the sum over odd p of

    L_p = Σ_{r odd} ν_r(X_p+1) w_r − [p seed]t_p.               (5)

This formulation lets us add the charges without reusing a
recipient's entire height on different payments.

Give each simple nonseed Mersenne copy an extra cost 1/2, paid
once out of the allowance M/2. For every other r the cost w_r
is at least 3/2 up to a total bounded adjustment. In fact at
a seed use r≥3. At a simple nonseed use h_r≥3. At repeated
nonseeds use w_r≥log₂ r−log₂(r+1)/e_r for odd e_r and
w_r≥log₂ r−1/e_r for even e_r. These bounds give 3/2
except for finitely many pairs (r,e_r), each contributing
boundedly many copies. They also give w_r≥2 for repeated
nonseeds r≥5 apart from finitely many pairs.

One further transfer is useful when a is odd. Then 3 is a seed.
Every simple nonseed r with h_r=3 pays a single odd copy to 3.
Move the cost log₂ 3 of that copy from the outgoing sum at r
to the incoming copy at r. Its supplier is unique. This transfer
does not affect W, since W never uses the target 3. It leaves
no negative cost at r, as r is simple and a nonseed. Thus for
odd a, every non-Mersenne copy to r≥5 now has cost at least
2 after bounded adjustments, with simple Mersenne nonseed copies
always counted separately at cost 1/2. Repeated Mersenne bases
satisfy the same repeated-base bounds.

The simple nonseed rows can pay W_p immediately. For a simple
seed with W_p>0 the same is true including its subtraction.
We next verify that the other debits and the exponent terms
are covered.

### Even exponents

For e_p even, t_p=1 and every odd output prime r is 1 mod 4.
Hence even before any transfers w_r≥log₂ r−1. Since r≥5,
the total after a possible one-bit seed debit is at least

    (1−1/log₂ 5)(H_p−1)−1.

This is ≥H_p/4 except for bounded H_p, hence at a bounded
aggregate cost. For large e=e_p, group the outputs by
d=ord_r(p)/2 as in [OrderPowers](OrderPowers.md).
Those with d<√e have total log weight at most
O(τ(e)√e log₂ p + log₂ e), including lifting. All others
have r≥2√e+1 and lose at most a fraction 2/log₂ e of their
weight to the one-bit discount per copy. Since τ(e)=e^o(1),
this proves the claimed choice of c(e).

### Odd exponents and the seed debit

At a row p of odd exponent let k count copies going to simple
nonseed Mersenne primes and b the remaining odd copies, with
multiplicity. For each d>1 dividing e_p, a primitive prime
divisor of p^(2d)−1 has order 2d and divides X_p+1. The
[Zsigmondy exceptions](https://mathworld.wolfram.com/ZsigmondyTheorem.html)
do not apply to odd p and d>1. These primes are distinct.
Thus b+k≥τ(e_p)−1. At a seed p>3 there is a further d=1
prime since no Mersenne prime above 3 divides 2^a+1. This
gives b+k≥τ(e_p) there.

A nonseed with odd e_p≥3 gets at least (τ(e_p)−1)/2, enough
for (2). For p=3 a possible two-bit debit is absorbed by
the same estimate up to an absolute constant. At a seed p>3
with t_p=1 the credit after the debit is at least

    (3/2)b+k/2−1.

For b≥1 this is at least (b+k)/6. If b=0 then all odd outputs
are distinct Mersenne primes and p≡1 mod 4, so
[UnitExponent](UnitExponent.md) gives e_p=1. When k≥2 there
is no deficit. The exceptional k=1 case is treated below.

At t_p=2 we have odd a and p≡3 mod 4. We must have b≥1,
since every simple nonseed Mersenne prime is 1 mod 3 and
4h_p−1 would otherwise be divisible by 3. If b≥2 then

    (3/2)b+k/2−2 ≥ (b+k)/6.

If b=1 and its target is ≥5, the improved cost 2 suffices
when k≥1. For k=0 the case b=1 requires e_p=1, so only
nonnegativity is needed. If b=1 with target 3 the credit
is log₂ 3+k/2−2, sufficient for k≥2 and nonnegative for
k=1. For k=0 this only involves X_p=11. For k=1 and e_p>1,
write X_p+1=12(2^j−1). As p≡−1 mod 3 by oddness of e_p,
and p≡3 mod 4, we have 12|p+1. Also p+1|X_p+1.
Since 2^j−1 is prime, p+1=12 or p+1=X_p+1. Thus only
p=11 can need an additional bounded allowance, using
τ(e_p)≤2 in this case.

### Single Mersenne children

In the outstanding t_p=1, b=0, k=1 case we have
p=2^(j+1)−3 with j≥2 and Mersenne child 2^j−1.
Its deficit is exactly 1/2. Since p≡5 mod 8 the order of
2 modulo p has dyadic part 4, so ν₂(a)=1. The fixed-coefficient
estimate of [PairSpacing](PairSpacing.md#a-uniform-count-for-fixed-coefficients)
with U=2, B=1 gives O(√a/log₂ a) such p. Also they have
distinct children among the M primes. This finishes (2).

## Smaller Mersenne loss for most binary exponents

Give each simple nonseed Mersenne copy cost b₀=1/4, raised
to 1/3 when ν₂(a)=1. Use τ(e_p)/12 for the odd exponents
above one. The nonseed argument still works since
(τ(e_p)−1)/4≥τ(e_p)/12. The even-exponent calculation
is unchanged. For t_p=1 at a seed the case b≥1 still
works, since (3/2)b+k/4−1≥(b+k)/12.

When t_p=1 and b=0 we need only cover the one-bit debit,
since e_p=1. The cases k≥4 work immediately. At k=3,
p=2∏(2^j−1)−1 is 5 mod 8, forcing ν₂(a)=1, and 3b₀=1.
The singleton case has already been counted. For k=2 the
seed has the form

    p = 2(2^i−1)(2^j−1)−1,             p | 2^a+1.

At t_p=2, the cases b≥2 and b=1 with the single target
at least 5 still work with the reduced costs. For b=1
with target 3, we have

    log₂ 3+k/4−2 ≥ (1+k)/12             for k≥3.

Here k=0 costs O(1), and k=1 with e_p>1 needs only p=11
as before. When k=1 and e_p=1, use the fixed-coefficient
bound of PairSpacing with U=12, B=1. For k=2 and e_p>1
we have

    12 | p+1,          p+1 | X_p+1 = 12(2^i−1)(2^j−1).

The divisor p+1 is proper, so either p=11 or the same
one-index bound applies. For k=2 and e_p=1 the outstanding
form is p=12(2^i−1)(2^j−1)−1 dividing 2^a+1.

For the two outstanding forms use the count estimate (1)
of [SeedMass](SeedMass.md) with multipliers 2 and 12.
The total count over A≤a≤2A is O(A^(4/3)/(ln A)²).
Hence it exceeds √A/ln A for at most O(A^(5/6)/ln A)
values of a, independently of n. Every discarded configuration
needs a bounded allowance. This proves the claimed refinement.

## Long odd trees or a second charge on the same height

Fix B≥2 and 0<ε<1. Use dyadic bands [X,2X) with X a power
of two. For a simple p call a tree eligible when it starts
at p, branches B ways at every internal vertex down to depth
floor(c ln ln p), and has no repeated vertex. Require every
edge r→q to satisfy q≤r^κ and q|r+1. Require every vertex
below the root to have **odd** exponent and at least p^(1−3κ)
distinct simple suppliers in the root band. Consequently
q|r^{e_r}+1 at every such step. The positive c will depend
on κ,B,ε.

Let A_bad(T) sum ln(1+1/p) at simple primes p≥T having no
such tree. Let Z(T) count the actual log₂ weight paid from
simple primes p≥T to even-exponent targets counted in W_p,
restricting further to targets q≥exp((ln ln X)³) in their
respective bands. Count each copy at log₂ q. Then

    ln max(T,Z(T)) ≥ exp(A_bad(T)) ln T − O((ln T)^ε).          (6)

In particular, at A_bad(T)≥δ>0, the quantity Z(T) is at least
T^{exp δ} exp(−O((ln T)^ε)) for large T. Every bit in Z(T)
contributes twice up to relative o(1) to the positive terms of
(2). Indeed the w_q are (1−o(1))log₂ q uniformly here and
the seed subtraction costs at most two per source having
at least one such large target. The target heights themselves
are counted at coefficient 1−o(1) by the even-exponent term.

### Proof

In a band write h=ln ln X, Y₀=exp(h³). Consider all primes
Y₀≤q≤X^κ with at least (2X)^(1−2κ) distinct simple suppliers
in the band. Discard the simple roots hitting any prime of
this interval with fewer suppliers, costing O(X^(1−κ))
roots. Discard also roots hitting any even-exponent member
of this heavily supplied set. For roots ≥T this costs at
most Z(T) roots. Denote the odd-exponent members of the
heavily supplied set by R.

First allow mergers at different parents. Within R use the
links q≤r^κ, q|r+1. Put D=ceil(2ch), and let S consist of
the members of R failing to have recursive branching B to
depth D. With c small enough,

    Σ_{q∈S} 1/q ≤ εh/4.                                         (7)

Indeed apply (6) of [Order4](Order4.md#keeping-many-viable-starting-vertices)
to S itself, with payments only and common v=0. That block
proof uses just the set of primes involved, of total weight
K, and gives depth at least floor(c₀K/(B+1+ln((h+C)/K))).
We may insist on q≤r^κ, since discarding targets above
the κ power of the band endpoint loses O_κ(1) weight in
the band sieve. All the hits used are r≡−1 mod q.
If K>εh/4 the resulting depth exceeds D for c sufficiently
small. Such a tree inside S would also work in R, impossible.

Next remove any roots at which two paths under consideration
separate and meet again within D+1 steps. The sum of their
reciprocals is at most

    O((D+2)³) (C ln X)^{2D+2} Σ_{q≥Y₀} 1/q² = O(exp(−h³/2)).

This is the collision argument of [Order5](Order5.md#excluding-all-collisions)
with one residue class per edge. The two paths may now have
different lengths. Take a common prefix and two internally
disjoint arms down to the meeting q. Sum reciprocals from
the root down, each fixed child s costing at most C ln X/s
for its possible parents and two distinct children s,t at
the split costing C ln X/(st) by the Chinese remainder theorem.
The parent exceeds st since 2κ<1. Strict descent excludes a
repetition within one path. The estimate counts all integer
candidates up to 2X and requires no fixed intermediate levels.

Every remaining failed root has fewer than B hits among the
primes of [Y₀,X^κ] outside S. Indeed all its hits there must
belong to R by the first two deletions. B viable children
would extend to the required tree, now without collisions.
The tested primes have weight at least
(1−ε/4)h−O_κ(ln h) by (7). Keep each independently with
probability 1−ε/8 and use the shift sieve as in (5) of
Order5 with v=0. The cost of the failed roots is at most

    O_{κ,B,ε}((ln X)^(−2+ε/2))

in reciprocal weight. The sieve cutoff exponent can be
decreased to a sufficiently small absolute constant, at a
bounded loss of test weight.

Take U=max(T,Z(T)(ln(2+Z(T)))²). Summing over bands touching
[U,∞) costs O((ln U)^(−1+ε/2)), since the even-target
deletion term is O(Z(T)/U), also of this order. Mertens
below U gives

    A_bad(T) ≤ ln(ln U/ln T) + O((ln T)^(−1+ε/2)).

As A_bad(T)≤ln 2 this proves (6). In removing the extra log
factor from U one may assume ln Z(T)≤3 ln T whenever Z(T)>0,
since otherwise the desired inequality already holds.

## Remaining issue

Even unrestricted height and arbitrary overlaps are allowed
in (1) and (2). A sequence with escaping abundance could still
have a large excess above 8^a, or many simple Mersenne primes.
No contradiction with the full valuation equations follows
from the present bounds.
