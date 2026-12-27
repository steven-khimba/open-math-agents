# Repeated-prime mass forces growth beyond `8^a`

Let `n` be unitary perfect, `a=ν₂(n)`, `Y=2^a+1`, and
`X_q=q^e_q` at every odd prime of `n`. Put

    h_q=oddpart(X_q+1),
    V=(∏_{q|Y} X_q)/Y,
    H=∏_{q∤Y} h_q.

For seed primes define

    C = ∑_{q|Y} ν₂(X_q+1),

and let `R` be the set of repeated nonseed primes, those `q∤Y`
with `e_q≥2`. Define their full log mass and the combined mass by

    T_R = ∑_{q in R} e_q log₂q,
    M_R = log₂V + T_R.

There is no bound on `n`, the number of primes, the exponents, or `VH`.

## Structural mass bound

The following inequalities hold for every unitary perfect `n`:

    n/8^a > V (∏_{q in R} X_q)^(1/2) / 2^(C+1),                 (1)

and hence

    log₂n > 3a + log₂V + T_R/2 − C − 1
           ≥ 3a + M_R/2 − C − 1.                               (2)

Equivalently, if `n/8^a≤K`, then

    2log₂V + T_R < 2C+2+2log₂K,                                (3)
    M_R          < 2C+2+2log₂K.                                (4)

Thus a large collection of repeated odd prime powers cannot be hidden
inside an unrestricted value of `VH`: its mass directly enlarges `n`
relative to the binary exponent. The only possible compensation is the
binary valuation `C` spent by seed rows.

For even `a`, every seed has binary cost one, so `C=s=ω(Y)`. For odd
`a`, every seed has cost at most two, so `C≤2s`. In particular under
the proposed counterexample bound `n≤8^a`,

    even a:   T_R < 2s+2−2log₂V,
    odd a:    T_R < 4s+2−2log₂V.                                (5)

These are bounds on the **full powers** at repeated nonseeds, including
their first copies. They also charge every excess copy at a seed through
`V`.

## Proof

The unitary-perfect identity and its 2-adic valuation give the exact
formula

    n = 2^a Y ∏_{q odd} h_q.

At a seed `q`, write `t_q=ν₂(X_q+1)`. Then

    ∏_{q|Y} h_q
      = (∏_{q|Y} X_q) ∏_{q|Y}(1+1/X_q) / 2^C
      = VY A_S/2^C,

where `A_S=∏_{q|Y}(1+1/X_q)>1`. Therefore

    n/8^a
      = VH A_S (Y/2^a)^2 / 2^C
      > VH/2^C.                                                  (6)

By the one-bit excess lemma of [Repeat58](Repeat58.md),

    H > (1/2) ∏_{q in R} q^(e_q−1).                              (7)

For every `e_q≥2`,

    q^(e_q−1) ≥ q^(e_q/2) = X_q^(1/2).

Multiply this inequality over `R`, insert it into (7), and then use
(6). This proves (1), and taking binary logarithms proves (2). The
rearrangements (3)–(5) are immediate.

## A stronger bound including the simple outputs

In fact [Tree56](Tree56.md) already used the pointwise inequality
h_q>√X_q at repeated bases, removing the one-bit loss in (1).
Write H₁ for the product of h_q over simple nonseeds, and put κ=5/8
for even a and κ=5/6 for odd a. Then

    H > κ H₁ 2^(2 T_R/3),
    n/8^a > κ V H₁ 2^(2 T_R/3−C).                               (8)

An even exponent has X_q≥9, so (X_q+1)/2>X_q^(2/3).
For odd exponents ≥3 the bound q^(e_q−1)≥X_q^(2/3) applies.
The proof of [Repeat58](Repeat58.md#retaining-the-exact-mersenne-loss)
on those odd exponents gives the combined factor κ. This proves
the first inequality, and (6) proves the second.

Consequently, for n≤K8^a,

    T_R < (3/2)(C + log₂(K/κ) − log₂V − log₂H₁).                 (9)

More precisely each even exponent can be charged log₂ X_q−1
and every odd repeated exponent can be charged (e_q−1)log₂ q
with the same single factor κ.

## Consequences for a hypothetical small family

When n/8^a stays bounded, (6) already gives log₂(VH)≤C+O(1).
There is therefore no regime here with log₂(VH) growing faster
than s=ω(Y). Formula (9) yields

    T_R ≤ 1.5s+O(1)    for even a,
    T_R ≤ 3s+O(1)      for odd a.

For D=|R| the product of the first D odd primes squared gives
D log D=O(s). If s is bounded, all repeated nonseed blocks and
all extra seed copies can be fixed on a subsequence. Neither s
nor n/8^a is bounded by these arguments.
