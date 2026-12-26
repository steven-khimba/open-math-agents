# Removing the repeated-prime exception in the payment bound

Use the notation of [ClosedChains](ClosedChains.md). In particular
a=ν₂(n)=km, k a power of two, T=τ(m), h=Ω(m), w=ω(m), and B
counts the **first indices** of seeds whose trees touch a split.
A first index is ord_p(2^k)/2. At every odd prime select at most
one incoming payment from the identity ∏(X_v+1)=2n, where X_v
is the full power of v in n. Follow selected edges from 2. Let
Q be the product of all **unselected** odd payments from 2 and
from the reached vertices. No other payments are charged. Use
binary logs and let r be the total number of split odd primes.

**Results.** Uniformly as T→∞,

    log Q ≥ (1/2−o(1)) B log B ≫ T^(77926/77927) log T.            (1)

Under either length or size condition following ClosedChains (2)
this gives log Q ≫ T log T, with a constant depending on that
condition. It also gives that conclusion unconditionally whenever
w is even, by ClosedChains (3) and h≪1+B. It holds for every w
when 2^23 does not divide a by the first binary factor obstruction
in ClosedChains.

Independently, as h→∞, with ε=1/100000,

    log Q ≥ [h+(1+ε)(h−r)_+−o(h)] log h,                         (2)
    log Q ≥ (2+ε−o(1)) h log h      for whole selected payments.

In particular the factor W in [TerminalCost](TerminalCost.md) can
be deleted **even for m=ℓ^h with ℓ|2^k+1 and ℓ varying**. That is
the only new case of (2). The proof of (1) does not need the
shifted hyperbola argument. Both results permit Q to be large.
Taking largest payments yields the same lower bounds on the product
of X_p divided by its largest incoming payment over all odd primes,
since that product includes every factor in Q.

## Assign all copies by first index

Regroup with a=bc where b=k or kp for an odd prime p|m and
c=a/b. Set i(q)=ord_q(2^b)/2 at a seed and write

    F_d=Φ_{2d}(2^b),   N_d=bφ(d),   Λ_d=2^N_d/F_d,
    g_d=bd/rad(d),      d|c.

Assign the entire q-part of 2^a+1 to i(q), even if unselected.
Put selected descendants of each selected seed in its group.
Write V_d for the product of unselected odd payments from the
group, including unselected binary payments assigned to d, and
J_d for the product of X_v divided by its selected input over
the group's vertices. Then

    ∏V_d=Q,      ∏J_d<2Q,      gcd(J_d,J_e)=1       (d≠e).

For clarity write A_odd for the product of 1+1/X over the
reached odd vertices and S for the sum of their binary steps.
Cancellation of all selected payments gives

    A_odd = 2^S Q / ((2^a+1)∏J_d),
    (1+2^(−a)) A_odd = 2^(S−a) Q / ∏J_d > 1.

The second line includes the binary row. Since S≤a+1, the
middle inequality follows.

Discard the at most w indices gaining copies as in ClosedChains.
At any remaining d the assigned binary product is F_d/L_d.
Here L_d=1 or a single prime ℓ|c, since a loss occurs only
at i(ℓ)ℓ^j, j≥1, and ℓ is the largest prime of this index
as i(ℓ)|(ℓ−1). Discard the first loss for each ℓ. Subsequently
L_d≤g_d since ℓ²|d at any remaining loss. Also discard indices
where L_d>1 divides J_d, at most w by pairwise coprimality.

Writing A_d for the abundance of the selected odd rows in a group,
cancellation gives

    A_d = Λ_d R_d,       R_d = 2^t_d L_d V_d/J_d,                  (3)

with t_d the step sum less N_d. In particular ∑(A_d−1)≤1.
A touched first index always has V_d J_d>1. Indeed, along
a route from 2 through a seed to the first split, the first
unselected payment contributes to V_d, or the whole route is
selected and the last vertex has extra input. No assignment
to split primes outside the selected forest is needed.

## Retaining enough groups

By ClosedChains, B≫T^(77926/77927) as T grows. Put
U=(log T)√(log log T). If the largest prime p of m is at
least U take b=kp. Then g_d≥U.
The original index i becomes i/gcd(i,p), so at most two original
indices coalesce. Otherwise take b=k. In this case w=o(log T)
by the elementary prime counting bound. The indices with g_d
below U number at most U·2^w=T^o(1), since g_d
and the support determine d. In both cases the discarded O(w)
indices above cost o(B). Thus we have H≥B/2−o(B) touched groups
with g_d≥U. Use their actual count for H. The Möbius
product gives |Λ_d−1|≤2·2^(−g_d).

For the exceptional case in (2), take b=k and indices ℓ^j,
2≤j≤h. We do not require these groups to be touched. Every
L_d=ℓ and all but o(h) satisfy the same scale and coprimality
conditions, so H=h−o(h). In both constructions R_d=1 would
require L_d=1 and V_d=J_d>1 by oddness, coprimality and the
touch condition when L_d=1.

## Counting small payments even with an arbitrarily large L

We prove that for fixed η in (0,1), only o(H) retained groups have
V<H^(1−η), omitting subscripts. We may assume log Q≤3H log H
since otherwise the desired bounds hold already. Fix K≥4.
At most (3H+1)/K groups have J>H^K. Those with R=1 and
V<H^(1−η) number at most H^(1−η) by coprimality of the J's.

For the rest, the denominator of R in lowest terms is at most
2 L H^K. Indeed if t≥0 use J, and otherwise 2^(−t)J≤2LV
by R≥1/2. Hence |R−1|≥1/(2LH^K). Since g≥U, U/log T→∞ and L≤g,
the error in replacing A by R is o(1/(LH^K)). Thus δ=R−1
is positive and

    δ/2 ≤ A−1 ≤ 2δ.                                               (4)

Every terminal X in a group has X+1=2^s u with odd u dividing V.
Using [TerminalCost (4)](TerminalCost.md#2-a-terminal-with-a-controlled-exponent)
with V in place of O, the sum of reciprocals on paths ending
at terminals larger than Y is at most 3J(log V+4)/Y. This is
valid since the product of all terminal odd parts divides V,
without the artificial correction L. As ln A≥(A−1)/2, at
least one terminal therefore satisfies

    1/(2δ) ≤ X ≤ 24 J (log V+4)/δ.                               (5)

For δ≥H^(−K−4) this gives only O_K(log H) possible s per u
and hence o(H) distinct terminals when u≤V<H^(1−η).

For the smaller δ, **fix L**. Two such ratios have quotient

    R₁/R₂ = 2^(t₁−t₂) V₁ J₂/(V₂ J₁).

This quotient lies between 1/2 and 2, hence has denominator at
most 2H^(K+1) by the same normalisation. Its distance from one
is at most H^(−K−4), so it equals one. All these groups at this L
therefore share the same δ. Equation (5) again permits only
O_K(log H) consecutive values of s per u, however large the
first value. There are w+1=O(log H) choices for L. Distinct
groups cannot use the same terminal. This costs o(H) further
groups. The exceptional proportion has upper limit at most
3/K for every fixed K.

Summing log V and then letting K increase and η decrease proves
(1) and the coefficient one in (2). For odd a, in the original
decomposition g is odd. Section 3 of ClosedChains excludes large
unchanged untouched negative layers. The small-g count there is
O(2^w)=O(1+B) by (3) of that note. Thus T≪1+B as asserted.

## Counting lemma for shifted dyadic targets

**Lemma.** Among the retained groups with J=1, all but o(H)
have V>H^(2+ε). This is uniform for the prime-power exception
and for the groups used in (1). In the latter application L
can take O(log H) distinct values.

**Proof.** Fix L, keeping the global scale H. All counting
bounds for the groups at this L below save a power of H and
therefore allow summing over these choices. Before splitting
by L discard at most H^(1−ε) groups with A−1>H^(−1+ε) by the
abundance sum and the at most two containing a base 3 or 5.

Consider J=1 and V≤H^(2+ε) at this L.
Here R≠1 by the group selection. The denominator is at most
2LH^(2+ε), so the argument of (4) still gives δ=R−1>0 with
A−1 comparable to δ. For δ<H^(−4)
the quotient argument gives one common δ since the denominator
of a ratio is now at most 2H^(2+ε). This also fixes V by oddness.
Equation (5) permits only O(log H) possible s for each divisor u
of this V. Hence at most H^o(1) groups occur in this range by
the elementary divisor bound.

For the other groups write N=2^(−t)/L, so R=V/N. Apply
[ShiftedTerminals](ShiftedTerminals.md) with its O replaced by V.
Here are the changes needed because N may be nonintegral.

* We already have R−1≥H^(−4). Thus some terminal is ≤H^6
  by (5), which suffices for O(log H) possible exponents
  and at most H^o(1) occurrences of any V.
* Since R lies in [1,3], N lies in [1/3,H^(2+ε)] and runs
  through a single geometric progression of ratio two. There
  are O(log H) choices independently of L. For each
  N the number of integers V in a window of width D is ≤1+D.
  Both counting discards of Section 1 of ShiftedTerminals follow
  with this bound. In particular for A−1≤H^(−1+ε) we have
  V−N≪V H^(−1+ε), and if every terminal exceeds Y=H^1.04
  then V−N≪V log H/Y by the terminal path bound.
* The remaining local identities use N/V=Λ/A and actual
  terminal odd parts dividing V. All vertices on small chains
  still have whole inputs. The shifted hyperbola estimate takes
  arbitrary real M=N or N/k' with k' the remaining cofactor
  in that note, so the subsequent count is unchanged.

For explicit error accounting, put d=1/25. The V<H^(2−4ε)
window costs O(H^(1−3ε+o(1))) groups. The no-small-terminal
window costs O(H^(1−d+ε+o(1))) groups. A terminal ≤H^(1+d)
with u<H^(1−ε) costs O(H^(1−ε) log H) choices. The remaining
one- and two-chain bounds from Section 5 of ShiftedTerminals
have exponents

    1−d+ε+.99(d+ε),    .8+1.99(d+ε),    1−d+ε+.96(d+ε)+27ε

up to o(1), all strictly below one. This proves the lemma.

## Summation for whole groups

At most r groups have J>1, since each contains a distinct
split vertex. The lemma and the small-payment count give

    log Q ≥ [H + (1+ε)(H−r)_+ − o(H)] log H,

using H instead of (H−r)_+ when every selected input in the
reached forest is whole. The proof may assume log Q≤3H log H
as before. This strengthens (1) with H≥B/2−o(B), and gives
(2) for the exceptional prime power since H=h−o(h).
For the other cases of (2) use TerminalCost directly with W=1.

## Checks and limitations

[Six Lean checks](LayerPayments.lean) cover local inequalities
and identities only. [Axiom report](LayerPayments.log). The
[replay](check_layer_payments.py) checks 2,051 group identities
in 1,034 forests and decompositions, 31,752 rational ratios
and 960 terminal windows. [Transcript](layer_payments.log).
The ratio tests use synthetic offsets, including one above
2^400. The estimates and the earlier analytic arguments are
written deductions. Neither verification establishes finiteness.
