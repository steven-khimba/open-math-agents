# Counting payments between primes with small binary costs

Let n be unitary perfect and a=ν₂(n). Use binary logs. Write
X_p=p^ν_p(n), t_p=ν₂(X_p+1) and h_p=(X_p+1)/2^t_p at odd primes.
Take J to be all odd primes of n with t_p≤2, and T the others.
Every prime dividing F=2^a+1 is in J because an odd prime with
t_p≥3 is 7 modulo 8, where the order of 2 is odd.

Let W be the product of all payments within J, counting copies,
and V the product of all payments from T to J. For p in J let D_p
be the part of h_p paid to T. Set L={p in J : D_p=1}. Let M count
the simple Mersenne primes in T receiving from J. Then

    log n ≥ 3a + log W + (1/2) log V
              + (log 5−2)|J∖L| − 2|L| − M log 5 − O(1).           (1)

Here M≪√(a/log a) as a grows. The loss of 2|L| is sublinear in
log W when |L| grows, since ∏_L h_p≥|L|!/4^|L| by distinctness.
In particular log n=3a+o(a) forces log(WV)=o(a). Equivalently, on the entire
collection of primes
paying at most two binary units, the log of the product of their
full powers is a+o(a). All but o(a) bits there come directly
from the binary row.

## Proof

The [seed weight method](SeedWeights.md) can be used after grouping
all primes of binary cost at most two, retaining their mutual payments.
Write H=∏_T h_q. The exact identities

    ∏_J X_p = F W V,      ∏_T (X_q+1) = 2^(a+1−Σ_J t_p) H

and the abundance bound ∏_T (1+1/X_q)≤2 imply

    n ≥ 2^(3a−Σ_J t_p) W V H.

Define a completely multiplicative weight f by f(q)=√q in J,
f(q)=5 in T except for simple Mersenne primes in T, which
get weight one. Take f(2)=1 and weight one at unused primes.
For q in T and e=ν_q(n) we have

    f(q)^e ≤ h_q f(h_q)

with a possible factor 8 at q=7. Indeed e is odd. For e=1
and h_q>1, we have h_q≥3 and h_q f(h_q)≥5, since 3 has weight √3.
For h_q=1 the weight is one. When
e≥3 and q>7 we have q≥23 and h_q≥q^e/(q+1)≥5^e.
For q=7 simply use 7^e≤8h_q.

Cancelling all payments in T gives

    ∏_J f(D_p) = f(V) ∏_T f(q)^e / f(h_q) ≤ 8 f(V) H.

Each nonempty D_p contributes a factor at least five unless
all its primes are simple Mersenne primes. Each such exception
uses a distinct one of the M primes. Their indices are distinct
primes summing to at most a+1, so splitting at √(a log a) and
using the prime counting upper bound gives M≪√(a/log a).
Since f(V)=√V, substitution proves (1).

## A uniform strengthening of the complementary factor estimate

For any U⊆J let W_U count only payments from U into J. The
contributions of L outside U to W are h_p≥X_p/4, so their
logs absorb the associated cost 2 each except for boundedly
many small p. The same proof gives

    log n ≥ 3a + log W_U − 2|U| − O(√(a/log a)).                  (2)

Use the set U of [FermatCofactors (4)](FermatCofactors.md#variable-complementary-factors).
For odd exponent at P the odd part of P+1 is paid entirely to J,
and for even exponent all of h_P goes to J. Thus

    log n ≥ 3a + Σ_U log P − 4|U| − O(√(a/log a)).

In particular when 2^a+1 or (2^a+1)/3 is prime this gives
log n≥4a−O(√(a/log a)) without any size restriction. This
supplements the stronger dense-range estimate in FermatCofactors.
Neither estimate rules out larger solutions.

[Exact controls](check_internal_payments.py) square the weights to
check the ledger on the five known examples and test 7,392 odd
powers for the local inequality. [Output](internal_payments.log).
