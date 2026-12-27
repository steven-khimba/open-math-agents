# Positive mass at a repeated odd hub

Let `n` be unitary perfect, let `a=ν₂(n)`, and fix an odd prime
`p` with full power `p^e || n`. Put

    f=ν_p(2^a+1).

Thus `f=0` when `p` is a nonseed. List the distinct odd supplier
rows of `p` as `X_1,...,X_k`, and write

    h_i=ν_p(X_i+1)≥1.

The odd valuation identity gives

    h_1+⋯+h_k=e−f.                                               (1)

No restriction on the paths between these rows, on other repeated
primes, or on `n` is imposed.

## The one-hub product bound

Every supplier is odd, so `2p^(h_i)` divides `X_i+1`. Consequently

    X_i ≥ 2p^(h_i)−1 = p^(h_i)(2−p^(−h_i)).

The hub and all its suppliers are distinct rows of `n`. Multiplication
therefore gives the unconditional inequality

    n ≥ 2^a p^(2e−f) ∏_{i=1}^k (2−p^(−h_i)).                    (2)

In particular, with

    λ_p=log₂(2−1/p) ≥ log₂(5/3)=0.736965...,

we have

    log₂n ≥ a+(2e−f)log₂p+kλ_p.                                (3)

The exact positive product in (2) is sometimes stronger than the
last display. For fixed `k` and fixed sum in (1), it is minimised
when `k−1` of the `h_i` are one and the remaining exponent is
`e−f−k+1`. This follows because the successive increments of
`log(2−p^(−h))` decrease with `h`.

## Consequences under `n≤8^a`

The proposed counterexample bound and (3) force

    (2e−f)log₂p+kλ_p ≤ 2a.                                     (4)

For a repeated nonseed, `f=0`, so if `E=e log₂p`,

    E<a,                                                        (5)
    k ≤ 2(a−E)/λ_p.                                             (6)

Thus every repeated nonseed full block is below `2^a`, and a block
whose height approaches `a` has very few distinct suppliers. This
is a one-hub statement and does not double-count suppliers shared
with other hubs.

For a seed hub, (4) retains the mandatory binary copies explicitly:

    2E−f log₂p+kλ_p≤2a.                                        (7)

The term `f log₂p` is already part of `log₂(2^a+1)` and is therefore
the correct allowance. Every copy beyond those `f` copies has to be
paid by an odd row and receives the doubled mass in (2).

## Selected feedback from descendants

Now use the notation of [HeavyReturns](HeavyReturns.md). Select `k`
distinct descendant sites returning `h_i` copies to `p`, and put

    b=e−∑h_i,        E=e log₂p,        B=b log₂p,
    D=log₂(e/b)=log₂(E/B).

The same multiplication, using only the selected sites, gives

    n ≥ 2^a p^(2e−b)∏_{i=1}^k(2−p^(−h_i)).                     (8)

Hence `n≤8^a` implies the exact feedback restriction

    2E−B+kλ_p≤2a.                                               (9)

HeavyReturns proves, as `D→∞`, that its positive expansion contains
at least `D−o(D)` light marked sites. In particular

    k≥D−o(D).

Substitution in (9), with `B=E2^(−D)`, yields

    E(2−2^(−D))+λ_p D−o(D)≤2a.                                 (10)

This supplements the HeavyReturns bound

    E2^(−D)=B ≥ (2−o(1))D.

The two inequalities constrain different sides of the feedback.
HeavyReturns says that the outside residue cannot be too small.
Equation (10) says that the hub together with the actual returning
rows cannot be too large.

Write `ρ=1−b/e=1−2^(−D)` for the fraction of the hub exponent paid
by the selected feedback. Dropping only the positive supplier term
from (9) gives

    E(1+ρ)<2a.                                                   (11)

For example, if `E≥(1+ε)a`, then

    ρ < (1−ε)/(1+ε),
    D < log₂((1+ε)/(2ε)).                                       (12)

Thus a seed hub of height at least `4a/3` can receive less than half
its exponent from such descendant feedback. A hub of height at least
`3a/2` can receive less than one third. These conclusions allow
arbitrary depth and branching in the return forest.

## Relation to the earlier return arguments

[ReturnRecurrence](ReturnRecurrence.md) already observes locally that
a selected site is at least `2p^h−1`, but uses this only to bound the
defect at successive cuts. [HeavyReturns](HeavyReturns.md) combines a
parity polynomial with a positive-series approximation and obtains the
two-vertices-per-doubling lower bound. Neither note multiplies the
selected supplier rows back into `n`.

Equation (2) is that missing multiplication. It is exact, elementary,
and independent of the rational `abc` input in [Feedback](Feedback.md).
It also complements [Mass59](Mass59.md): Mass59 controls the aggregate
mass of all repeated blocks, while (2) charges a second copy of the
mass at one hub through its actual suppliers.

The estimate does not by itself bound the number of hubs, since one
supplier can pay several different repeated targets and cannot be
multiplied independently for all of them. Its safe scope is one chosen
hub, or a collection of hubs equipped with disjoint supplier sets.
