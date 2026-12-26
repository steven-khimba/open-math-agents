# Which payments into branching or high rows can support a large binary exponent?

This note sharpens the conditional estimate of [Binary16](Binary16.md).
The new local estimate on strings uses only the finite word calculations,
base-2 primitive-root density and elementary prime distribution.
The global conclusion also uses the proposed geometric deductions of
Binary16. An optional improvement uses the Dedekind zeta ERH input in
[DenseDivisibility](DenseDivisibility.md). None of the large external
inputs or relative geometric arguments is certified here.

Write a=ν₂(n), e_p=ν_p(n), b_p=log₂ p and t_p=ν₂(p^e_p+1).
Let B be the odd rows with two or more odd targets or t_p≥9.
Let I consist of p in B with at least one incoming payment from
an odd row outside B. For each p in I keep only its incoming
payments from those odd rows outside B. Let N_p count them.
From each kept packet p^k trace backwards through unsplit odd
rows outside B, stopping before a split, B or the binary row.
The string may be empty. Let K_p be the largest k for which
this string contains a payment of **at least two binary units**
among its first C₀ steps. One may take C₀=2^66 from the finite prefix bound below.
Use K_p=0 when none does.

**Proposed bound.** For every fixed ε>0,

    a ≪_ε 1 + Σ_{p∈B} t_p
              + Σ_{p∈I} (N_p e_p^ε + K_p) b_p.                   (1)

Here N_p≤4√e_p. With the optional ERH input, one may replace
K_p b_p by

    min(K_p b_p, b_p^(2+ε)).                                       (2)

Thus the full height of B in Binary16 is unnecessary. A branch
supplied entirely from 2 or other members of B contributes only
its binary payment. At any p in I only the largest individual
payment with such an early nonunit step pays its full cost, up to a
constant. A large incoming packet p^k with only unit steps
in this initial reverse window costs at most O_ε(k^ε b_p) in its own string,
even when it is the only one arriving.

For instance, suppose Σ_B t_p=o(a), Σ_I e_p b_p=O(a) and
for every fixed L the portion of the latter sum on e_p≤L is
o(a). Then for some δ>0 the rows with K_p≥δe_p carry Ω(a)
full log height in I. With (2), for each fixed η>0 this remains
true on further requiring

    b_p ≥ e_p^(1−η)

for growing exponents. Indeed first take ε<1/2 so the terms
N_p e_p^ε b_p are negligible after removing bounded exponents
and then sending the cutoff to infinity. The share K_p<δe_p
costs O(δa) with a fixed constant. For the last refinement take
ε small enough that (1−η)(1+ε)<1, considering 0<η<1.
Then b_p^(2+ε)=o(e_p b_p) on the discarded growing exponents.
These are conditional exclusions, not bounds on Σ_I e_p b_p
in general.

## Primes dividing a power minus one

Fix δ>0. Suppose δπ(L) primes up to L divide m^d−1,
with integers m≥2, d≥1. For each ε>0,

    L ≪_{δ,ε} d^ε log m.                                           (3)

Here is a short proof using Brun–Titchmarsh. Group the primes
by the order u of m, a divisor of d. For u>D the prime is
1 modulo u. For D<u≤√L the count is O(L/(φ(u) log L))
by Brun–Titchmarsh, and for u>√L it is at most √L by the
integer count. Choose D=d^(ε/3) (decrease ε to at most one
if needed). Since τ(d)=d^o(1) and φ(u)≫√u, the count for the
first range is o(π(L)) as d grows. For the second range the
same is true provided L≥d^ε. Outside that condition (3)
already holds. The bounded d cases follow by taking the log
of m^d−1, or directly if it is one. Thus a positive proportion
have u≤D. Their combined log is ≫_δ L by the prime number
theorem, whereas it is at most

    Σ_{u|d, u≤D} log(m^u−1) ≤ D τ(d) log m.

This proves (3). The argument needs no uniform distribution
of m modulo the primes.

## A bounded number of long strings at each target

Consider a whole unary string outside B and outside the split
targets, ending in the packet p^k. Read it backwards from that
packet by w↦2^t w−1, 1≤t≤8. Its outputs are prime powers on
distinct bases. Let s denote the sum of its step sizes.
As in the finite part of the [EightSteps height argument](EightSteps.md#a-uniform-height-estimate-on-each-path),
all but O(1) of s lies in one consecutive run of ones. To use
that argument discard the initial reverse step if necessary.
For the remaining path the input to the selected run has log
height at most the initial log height plus 2^65, so the cost
preceding the run is at most 2^65+1 by the growth of w−1. The cost
after the run is bounded there too. Restore the discarded step
and extend the run maximally. Strings of bounded s can simply
be charged O(1).

Let z be the run input. There is a fixed finite set of rational
numbers r in (0,1] such that

    z−1 = 2^j (p^k−r)

with j bounded absolutely. In fact j is the prefix cost and the
affine substitution gives z=2^j p^k−D. If the prefix is empty,
r=1. Otherwise its last step is nonunit, so D+1 has valuation
one, j≥2 and r=(D+1)/2^j is dyadic with negative two-adic
valuation. In particular any r≠1
requires a nonunit step within the bounded initial window.
A payment of one at the immediate supplier alone would not
guarantee r=1. For example reverse steps 1,5 give r=17/32.

For every odd prime l≤L/2 at which 2 has order l−1, where
L is the length of the run, one has

    p^k≡r   (mod l).

Indeed otherwise two different entries 1+2^i(z−1) in the run
would be divisible by l. These primes have positive density by
the stated base-2 input. If r=1, apply (3) directly and obtain

    s ≪_ε k^ε b_p.                                                 (4)

For each fixed r≠1 at a target, choose a longest run among
the strings having that r. On any other such run with distinct
k, the same primes divide p^d−1 for d the positive difference
between its k and the selected exponent. Thus (3) gives
s≪_ε e_p^ε b_p. There are at most eight strings for each k,
since a final supplier power is precisely 2^t p^k−1 for
1≤t≤8, and a whole string is determined by that supplier and
its unique ancestors. Hence the number of exceptions is bounded
absolutely at each p. The same multiplicity bound, by filling
the smallest exponents first and using Σ k≤e_p, gives
N_p²≤16e_p.

For every exceptional string, s≪k b_p by EightSteps or just
the product of the primitive-root primes dividing z−1.
Its bounded nonempty prefix ensures k≤K_p. This proves the
claimed local estimate. In particular its use of a maximum
requires no bound on the number of suppliers.

## The optional uniform cap

When r≠1 write r=c/2^v in lowest terms with v≥1 fixed.
The same proof as [DenseDivisibility (1)](DenseDivisibility.md#dense-divisibility-lemma)
gives

    s ≪_ε b_p^(2+ε).                                                (5)

Here are the changes needed for uniformity in k. We are counting
a positive proportion of primes q≤x=L/2 dividing 2^v p^k−c.
Assume b_p≤x^u for u=1/(2+ε), and use the same second moment
for primes l in [x^(ρ/R),x^ρ], with 4ρ<1/2−u and R sufficiently
large. No divisors of k need be removed. The cyclotomic-field
estimate there puts all but an arbitrarily small proportion
in log weight among q with some such l dividing q−1. Exclude
q dividing 2cp at negligible cost. For each l form

    b=2^v p^(k mod l) c^(l−1),
    F=ℚ(ζ_l,b^(1/l)).

The valuation of b above 2 in ℚ(ζ_l) is v for every large l,
so [F:ℚ]=l(l−1). The target congruence makes b an l-th power
modulo q and hence q split completely in F. The discriminant
estimate there is log |Δ_F|≪l³ log(2cpl), since the reduced
exponent is at most l−1. With the same Dedekind zeta ERH bound
the sum of the split-prime weights over l is at most

    x Σ_l 1/(l(l−1)) + O(x^(1/2+4ρ+u) (log x)²) = o(x).

This contradicts positive density, proving (5). In particular
there is no additive power of log k here. The fixed, nonzero
valuation at 2 is what permits that improvement.

## Global accounting

Write S for the split vertices. In [Binary16 (1)](Binary16.md)
the log radical on the right can use I instead of all of B.
Indeed every terminal packet charged to B in its tracing and
summation entered from outside B. The same holds for the
odd-exponent source argument there. Thus

    Σ_{v∈S outside B} H_v ≪ 1+Σ_{p∈I} b_p.

Delete B, the split rows and sinks outside B. Each remaining
component is a unary string as above, since whole targets
strictly decrease and unsplit vertices have unique supply.
Those ending at split rows outside B cost in total at most
a constant times their full log heights by EightSteps, and
those ending at the bounded sinks cost O(1). The deleted rows
outside B have bounded t_v and their count is covered by the
same estimate. For strings entering B sum (4) and the
nonexceptional bounds, and use K_p b_p, optionally clipped
by (5), on the bounded exceptional list at each p. Finally
Σ t_v=a+1 gives (1) and (2).

## Audit of the inherited split argument

The following points were checked in rereading Binary16.

* The merger conic uses only equal incoming packets, not a
  half-share assumption at their destination. Its two roots
  at either source are forced to be prime by the simple-zero
  fibre over zero and the height count.
* In the cubic case the estimate d≥l yields m≤2d. Equality
  alone does not force the sparse polynomial (6). That form
  is used only after an extra perfect-power or predecessor
  constraint supplies the missing gap.
* In the rotation step r divides D₀ and Nl, whereas
  3Nl=3D₀−2r. Division by r gives a contradiction modulo
  three. The first coefficient reached at degree D₀ is
  nonzero by the binomial expansion when f₀≠R'.
* An initial cut may start at a vertex without incoming
  square arc. Only its first step may then lose a bounded
  factor from the packet exponent. Following steps have
  an incoming arc, permitting the grouped growth estimate.

Direct integer checks covered all 32,768 empty or nonunit-ending
reverse prefixes through five steps, confirming the dyadic
valuation distinction. The order grouping was checked on 5,803
hits q dividing p^d−1 for odd primes p<60, q<300 and 1≤d≤100.

This audit found no new contradiction in those deductions.
It is not independent verification of the relative height
argument, the external theorems or the earlier finite searches.
The bounds do not rule out a large sum of high payments,
large heights supplied by suitable strings, or large total
heights on I.
