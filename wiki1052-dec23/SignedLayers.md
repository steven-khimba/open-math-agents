# A signed digit bound with partial prime payments

Let a=v₂(n)=Bm for a unitary perfect n, with m≥3 odd. Write
Y=2^a+1 and X_q=q^v_q(n). Each odd q has incoming payments equal
to the nontrivial q-parts of X_p+1 over all p, including 2.
Their product is X_q. At every odd q select one payment M_q. Give
the payment from 2 priority **at primes dividing 2^B+1**. The other
choices are free, for example a largest payment. Put

    G = ∏_{odd q} X_q/M_q,      R = a+1−#{odd primes dividing n}.

Unlike the [whole-power result](DefectCarry.md), R here counts
only excess valuation at 2. A prime with several suppliers is
allowed to be a child even when its chosen payment is incomplete.

**Result.** Uniformly as m grows, with binary logs,

    R + 2 log G ≥ (1−o(1)) log m · log log m / log log log m.       (1)

For B=1 the only priority requirement concerns 3. In particular
bounded excess valuation at 2 and polynomially bounded G are
incompatible with unbounded odd a. This allows large G or large R
and gives no uniform conclusion when the odd part of a stays small.

## 1. An exact signed weight

Set N=Bm, X=2^B and F=(2^N+1)/(X+1). For any integer J not
divisible by X+1, the number of terms in any representation of
FJ as a sum of signed powers of two is at least

    m for B≥2,       (m+1)/2 for B=1.

These bounds are attained for J=1 by the alternating quotient
expansion when B≥2, and the ordinary binary expansion when B=1.

Reduce exponents modulo N, reversing sign at every wrap since
2^N≡−1 modulo 2^N+1. Combine equal positions by cancellation
or carrying, wrapping again if needed. Each operation reduces the
number of terms, so eventually the occupied positions are distinct.
The residue is nonzero and remains nonzero after any rotation by
a power of two. Each rotated signed integer is still a multiple
of F and has absolute value at least F.

Let T=2^(N−B). There cannot be B+1 consecutive empty positions
on the circle. Rotating these to the top would give an absolute
value below T/2, whereas F=(XT+1)/(X+1)>T/2. For B=1 this proves
the claim. For B≥2 rotate any B consecutive empty positions to
the top. Both positions immediately below them must be occupied.
Missing either gives absolute value below 3T/4, while X≥4 gives
F>3T/4. Reading downwards, every gap of distance B+1 is therefore
followed by a gap of distance one. Pairing these disjoint gaps
bounds the mean distance by B. The sum of the distances is N.

## 2. Clearing the extra payments

The old primes dividing X+1 account for exactly (X+1)γ in Y,
where γ=∏_{q|X+1 prime} q^v_q(m) divides m, by odd lifting.
The other seed primes account for F/γ. Start with the latter
payments selected from 2 and follow all selected arrows. This
is a forest by uniqueness of the chosen parent. No old prime is
reached, by the priority rule. Put

    J_v=X_v/M_v,       J=∏_{reached v} J_v,
    E_v=(X_v+1)/(2 ∏_{children w} M_w),
    E₀=(F/γ)/∏_{roots v} M_v,      A=E₀∏ E_v.

Thus gcd(J,X+1)=1. Every odd factor in the product defining A is
from an unselected payment, counted with its original multiplicity.
The two-adic contribution is at most 2^R since ∑ v₂(X_q+1)=a+1
over odd q. Therefore A≤2^R G and J≤G. Put z=log(AJ).

Write D_v for the product of J in the subtree at v. To expand
D_v(M_v−1), use

    D_v(M_v−1) = (2E_v−1−J_v) ∏_w D_w
                   + 2E_v [ ∏_w D_w M_w − ∏_w D_w ].

In the bracket write D_w M_w=D_w+D_w(M_w−1). The constant
product cancels. At the roots expand

    FJ = γ E₀ ∏_r [D_r + D_r(M_r−1)].

As in DefectCarry, each term corresponds to an antichain, now
among vertices with E_v J_v>1, also allowing the empty antichain.
The factor 2 at every continuing vertex is a shift of the exponent.
Each stopping coefficient satisfies |2E_v−1−J_v|≤2E_v J_v.
Subtree factors are disjoint, so the remaining signed coefficient
has magnitude at most γ AJ 2^s, where s is the number of marked
vertices and s≤z. A leaf has E_v=(X_v+1)/2≥2. The leaf multipliers
are distinct integers at least two, including for incomplete payments. Hence with L leaves
we have (L+1)!≤2^z and at most (1+z/L)^L terms, or one term if
the forest is empty. Expanding signed coefficients into bits and
using Section 1 gives

    m/2 ≤ (1+log m+2z) (1+z/L)^L.                                 (2)

If z≥(log m)² the result follows at once. Otherwise the logarithm
of the first factor is O(log log m). As in DefectCarry, the
factorial bound then forces z≥(1−o(1))log m·log log m/log log log m.
This proves (1).

## 3. A cut by residue class

There is a different use of the same proof, related to the earlier
[high-row bound](../erdos1052-research/research/erdos1052/erdos1052-odd-index-binary-weight.md).
Suppose m=ℓ^u for an odd prime ℓ, let k be the power of two in a,
and set Q=kℓ^(v_ℓ(B)+1). Restrict the forest to primes congruent to
1 modulo 2Q and not dividing X+1. Stop before any other child,
including its payment in E_v. No priority rule is needed here.
Every new seed prime is allowed since its order has dyadic part 2k
and its ℓ-adic valuation exceeds v_ℓ(B), as it divides Y but not X+1.

Now A includes the payments leaving the restricted forest. Every
J_v and E₀ is 1 modulo 2Q. From the row identity E_v≡1 modulo Q.
Thus s≤z/log(Q+1) and the antichain count is at most 2^s. We have

    m/2 ≤ (1+log m+2z) 2^(z/log(Q+1)).

If z≥(log m)^3, the following logarithmic estimate is automatic
when Q≤m^C. Otherwise the logarithm of the first factor is
O(log log m). Thus when Q≤m^C for a fixed C and m grows, this yields
log(AJ)≥(1−o(1))log m · log(Q+1), with arbitrarily large incoming
payments from other components. For J=1 the expansion is positive
and the left side may be increased to the exact binary weight
1+B(m−1)/2 of F. The restriction changes A, so this estimate
cannot be substituted into (1) without accounting for those exits.

## Checks

[Lean](SignedLayers.lean) checks the two gap inequalities, the
cyclic count, the local expansion and its coefficient bound.
[Axioms](SignedLayers.log). [Integer checks](check_signed_layers.py)
include breadth-first minimum weights for 19 small parameter pairs,
5,472 multiples, and 11,854 synthetic expansion vertices, including
partial payments. The 16 restricted forest and interval pairs from
the five examples include no partial payments. Two further local tests
use 11²+1=2·61 and 43²+1=2·25·37 with a partial seed input.
These test negative coefficients and branching without asserting
global balance. [Output](signed_layers.log).
The general proof remains a written argument.
