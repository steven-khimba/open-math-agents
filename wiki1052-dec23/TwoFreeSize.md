# A size alternative after deleting two steps per seed tree

Let n be unitary perfect, a=v₂(n), Y=2^a+1, and use binary logs.
Write X_q=q^v_q(n), t_q=v₂(X_q+1) and h_q=(X_q+1)/2^t_q for
odd primes of n. A seed is a prime p of Y, with M_p=p^v_p(Y).
Start a tree at every full power X_p and include all whole children,
meaning X_q divides X_p+1. As in [FreeTree](FreeTree.md) these
trees are disjoint, and the factor

    U_v = h_v / ∏_{children q} X_q

is precisely the odd output from that vertex to primes with
multiple suppliers. At each tree omit up to two t_v of our choice.
The largest two minimise the following cost. Use exponent **1/3**
here and take every seed tree.

    Z_i = ∑_{tree i} (log U_v)^(1/3) + ∑_{unomitted t_v≥9} t_v^(1/3),
    Z = ∑ Z_i,       E=max(0,log(n/8^a)),         L=log(2a).

**Size alternative.** For all sufficiently large a, at least one holds.

1. E ≫ √(a L).
2. Z ≫ (a/L)^(1/4).
3. At least half the bits of Y, in the sense of a/2, come from
   distinct primes of the exact form

       p=2(2^i−1)(2^j−1)−1,     i<j,      2^i−1 and 2^j−1 prime,

   where both Mersenne primes are actual whole children in n.
   Each such seed occurs to exponent one in n. Across all these
   pairs the indices are distinct.

The implicit lower constants are absolute. Alternative 3 is
possible for at most O(A/(log A)²) different a in [A,2A].
It requires ≫ a^(1/3) distinct Mersenne primes in n with indices
at most C a^(2/3) for an absolute C. An unbounded sequence of
this type thus gives limsup log π_M(X)/log X ≥ 1/2, in the
notation of [TwoFreeTree](TwoFreeTree.md#what-the-second-alternative-costs-in-mersenne-primes).
No upper bound on the number of Mersenne primes is assumed.

In particular, away from those exceptional a, when there is
bounded total log payment to split primes from these trees and
each tree has at most two steps of size ≥9, we have

    n ≥ 8^a · 2^(c √(a log a))

for some c>0. The sign of this conclusion matters. It leaves large
n possible. This argument uses neither abc nor the prime distribution
inputs to TwoFreeTree. It uses the elementary [variable branching
estimate](VariableBranching.md), an elementary special case of [UnitExponent](UnitExponent.md)
and an upper bound for the prime counting function.

## The uniform inequality

Put S=1+Z+√(a/L), B=E+S. We prove that the log sum W of actual
direct pairs from the proof below satisfies

    log Y ≤ W + O(B + √(a S B)
                     + a^(2/3) [(1+Z)^(2/3) B^(1/3)+Z]).       (1)

In particular if E=o(√(aL)) and Z=o((a/L)^(1/4)) then W=a−o(a).
This is stronger than requiring a positive share.

Let s be the seed count. A positive Z_i is at least 1. In a tree
with Z_i=0 every leaf is a Mersenne prime and at most two vertices
have t≥9. Selecting one leaf in each such tree gives distinct
prime indices with sum ≤a+1 by the binary valuation identity.
There are O(√(a/L)) of them, by counting primes up to √(aL) and
using the sum bound above this threshold. Thus s≪S.
By the [exact size identity](ScaleDensity.md#exact-size-identity-and-a-growth-alternative),

    ∑_{p seed} log w_p + ∑_{q odd nonseed} log h_q ≤ E+2s ≪ B,
    w_p=X_p/M_p.

Every immediate whole child q of a seed is a nonseed. There are
O(B) immediate children altogether. Each with h_q>1 costs at
least one in the preceding sum, and all with h_q=1 are distinct
Mersenne primes, counted as above. Write

    B_p = 1+log w_p + ∑_{immediate children q} (9+log h_q).

Then ∑ B_p ≪ B. Only these first-level costs need the size bound.

## Keeping up to two children

At each seed retain only the immediate children whose own step
was omitted and is at least nine. Let k be their number, at
most two. Fold the other immediate children into the coefficient
U in

    M_p w_p = U ∏_{retained q} (2^t_q h_q−1) − 1.

Here U=2^t_p U_p times the folded full powers, with t_p≤2 by
the seed order observation in [EightSteps](EightSteps.md).
For the parameter A_p=k+1+log(U w_p ∏_{retained q} h_q) we get

    A_p ≪ B_p + Z_i³.

Indeed log X_q≤t_q+log h_q, all folded t_q≤8 are covered by
B_p, and the remaining folded costs together with log U_p are
at most the cube of the sum of their cube roots.

When k≤1, VariableBranching gives log M_p ≪ √(a A_p),
using also M_p≤Y to absorb A_p if A_p>a. With k=0 simply use
M_p≤U and M_p≤Y. When k≤2 we always have

    log M_p ≪ a^(2/3) A_p^(1/3).

Apply this latter estimate to all positive-cost trees and also
to the at most four zero-cost trees with a leaf of step size ≤8.
The only possible small leaves are 3,7,31,127. Hölder gives
combined weight at most

    O(a^(2/3) [(1+Z)^(2/3) B^(1/3) + Z]).

For the remaining zero-cost trees with k≤1, Cauchy gives combined
weight O(√(a S B)).

## The remaining trees

In a remaining tree with k=2, all leaves have step size ≥9.
Both immediate children must be leaves, since there can be only
two such steps anywhere in the tree. There is no third child
for the same reason. Thus

    X_p = 2^t_p (2^i−1)(2^j−1)−1,     i<j odd primes.

The case t_p=2 forces 3|X_p since both children are 1 modulo 3.
Discard this possible single tree with the other bounded
exceptions using the k≤2 bound. For t_p=1 the product formula
gives X_p≡1 modulo 4. The exponent of p in n is odd, since
a Mersenne child is 3 modulo 4 and divides X_p+1. Thus p≡1
modulo 4. If the exponent exceeds one, (p+1)/2 is a nontrivial
proper divisor of the product of the two Mersenne primes by
factorisation of an odd power plus one. It would have to equal
one of them, contradicting (p+1)/2≡1 modulo 4. Hence X_p=p.
Hence M_p=p and these primes contribute their whole log to W.
This proves (1).

## Consequences

For sufficiently small absolute c>0, if E<c√(aL) and
Z<c(a/L)^(1/4), then S=O(√(a/L)), B=O(c√(aL)) for all sufficiently
large a. The error in (1) is at most O((√c+c)a)+o(a), with the
implied constants independent of c. Choosing c proves the trichotomy.
Even with E=O(√a) one obtains Z ≫ a^(1/4) if W<a/2,
with a constant depending on the size bound.

The [two-index estimate](VariableBranching.md) with w=1,
U=2 and both h_q=1 bounds i+j and log p by O(a^(2/3)).
Consequently W≥a/2 requires ≫ a^(1/3) distinct pairs. For the
exceptional set of a, apply the first moment in [SeedMass](SeedMass.md)
with multiplier 2. That sum includes every possible direct pair,
irrespective of n, and is O(A²/(log A)²). Each exceptional a
uses at least A/2 of it. This proves the claimed count without
counting possible n at the same a more than once.

## Checks

[Integer controls](check_two_free_size.py) check the exact size
identity and 17 choices of retained children across the five known
examples. They compare 26,624 direct divisibility tests with the
half-order criterion, including 58 positive hits. As a separate
local example, i=13 and j=17 give the prime 2147205121, whose
least possible a from divisibility alone is 536801280. This gives
a real instance of the direct pair congruence, without establishing
a unitary perfect number. [Output](two_free_size.log). The
inequalities and asymptotic counting argument are written proofs.
