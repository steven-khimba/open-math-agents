# The return cost lies across a directed vertex cut

Assume [ReturnCut18](ReturnCut18.md)'s conditional inputs, with
arbitrary binary exponent a tending to infinity. Use its notation
H_u, H, Y, M_uv, m_uv, e_v, d_v, τ_u and the all-a forbidden test.
Fix δ>0. Here a seed is eligible if log₂ v≥δ d_v. Let

* B be the sum of **all binary copies** at eligible seeds,
* F be the sum of all forbidden payments to eligible seeds,
* P_J be the sum of odd payments of multiplicity ≥J outside F.

Fix K≥0 and D≥1. Of F let F* include all edges with
H_u≤D log₂ v and any at most K other edges at each supplier.
Use weights throughout. The choices can depend on n.

The following conclusions hold if H=O(a). The same statements
hold without this cap on replacing an o(a) error by o(H).
Thresholds tending to infinity below may do so arbitrarily
slowly as specified in the construction.

**Placement.** For any J=J(a)→∞, there is a set U of odd
vertices, containing all eligible seeds and all vertices with
e_v≥J, such that

    B + F* + P_J ≤ B(U) + I(U) + o(a)
                  ≤ Σ_(u∈U,v∉U, H_u>C H_v, edge unselected) M_uv
                    + o(a).                                        (1)

Here C may be any fixed positive constant, or tend to infinity
sufficiently slowly. B(U) counts all binary copies into U and
I(U) counts **all** odd payments entering U from outside.
The excluded selections on the right can be any fixed number
per source, independently of the choices in F*. The sum on the
right contains no payment into any eligible seed or any vertex
of exponent ≥J. In fact one can insist that every exterior
seed satisfy d_v>A H_v for any fixed A>0. The charging edges
must branch away from the selected payments, drop sharply in
full height, and leave the set U simultaneously. Cycles cause
no loss. The actual incoming payment I(U) needs no cap, no
order test and no assumption on multiplicity.

**Size.** In particular,

    log₂ n ≥ 2a + B + F + F* + 2P_J − o(a).                         (2)

Every forbidden copy is counted at least once even when many
such payments are small compared with the supplier's height.
Those in F* are counted twice. One may add to F* every remaining
forbidden payment of multiplicity ≥J. This is stronger than
charging a capped number of forbidden copies once in the
corresponding size estimate of ReturnCut18. Nothing here proves
that all large multiplicity or all returning mass vanishes.

## Uniform local estimates

Use fixed A≥1/δ, C≥1 and integer L≥1. Let E→∞ and E≤J.
Initially include the seeds v with d_v≤A H_v and every v with
e_v≥E. Write this set as U₀. Form U_t by adding successors
along edges H_u≤C H_v to U_(t−1), up to L steps. Equivalently
U_t consists of all endpoints at distance at most t from U₀
using those edges.

Take any moving u∈U_L with h=H_u→∞ and a witnessing path.
Every previous full height is ≤C^L h. If the start is a seed
with d_v≤A H_v, its binary order parameter is O(h).
Otherwise log₂ v≤C^L h/E=o(h). In this second case restart at
the last zero-base-rate vertex in the path. Its full rate is
positive, since it is either final or pays the next visible
prime. The same restart applies to a small intervening base
in the seed case. If the initial binary order is o(h) then
the seed base itself has log o(h), so this case is covered.
All paths have fixed length after extraction. The local
argument of ReturnCut18 consequently applies at u.

In particular τ_u=o(h), using the small-prime estimate at two.
More generally, for **every** sequence of prime sets S with
Σ_(r∈S) log₂ r=o(h),

    Σ_(r∈S) ν_r(X_u+1) log₂ r = o(h).                               (3)

To justify the uniformity over sets, on a restarted final power
of zero base rate use rational abc, which gives log repetition
o(h) for the entire successor. Otherwise the final prime is a
polynomial on the source line or on a fresh line as in Mixed9.
The polynomial for its shift has fixed degree and a nonzero
constant. Each distinct factor has negligible log repetition
by the corresponding full radical estimate. Each exponent in
the factorisation is bounded by the fixed degree. Thus a set of
radical weight o(h) also has total valuation weight o(h) on the
product. Small coefficients, denominators and the overall scalar
cost o(h) in total. This uses full radical on the distinct
factors, not a claim that the original polynomial is reduced.
For the primes of multiplicity ≥J the radical weight is at most
(h+1)/J. Thus **all** such outgoing edges together are negligible
at u even if their number grows.

Each individual forbidden payment to an eligible seed r is
also o(h) uniformly. If it were not, (3) would force
log₂ r comparable to h along a subsequence. Then d_r is
comparable as well by eligibility and log₂ r≤d_r+1.
The different-order lemma of ReturnCut18 excludes this
payment. In the high-exponent restart case its independent
odd-source argument excludes the shared prime outright.
There are at most D+1 edges with H_u≤D log₂ r for large h
and fixed D, hence their total and the K other choices cost
o(h). In fact no comparable-base forbidden payment occurs
for large h. The small-prime argument covers a chosen edge
even if its recipient exponent is arbitrarily large.

Summing gives

    Σ_(u∈U_L) τ_u = o(a),
    Σ_(u∈U_L, m_uv≥J) M_uv = o(a),
    Σ_(u∈U_L, edge in F*) M_uv = o(a).                              (4)

Indeed the estimates just proved are uniform as h tends to
infinity by the violating-sequence argument. For bounded h
there are only finitely many possible rows and bounded total
weight. Sum the remaining arbitrarily small proportion against
H. This proves (4) with errors o(H) even without a size cap.
All edges counted by F* and P_J end in U₀. This gives the
first inequality of (1) for every U_t. The same proof covers
the extra high-multiplicity edges in F.

## Locating the outward payments

Write O(U) for odd weight leaving U. The exact column and row
identities cancel every internal edge, giving

    O(U) + Σ_(u∈U) τ_u = B(U)+I(U).

All edges leaving U_t with H_u≤C H_v land in
U_(t+1) minus U_t. Their weight is at most the sum of H_v in
that layer. The L layers are disjoint, hence some 0≤t<L
has this bound at most H/L. Of the remaining outgoing edges,
any K' selected per source cost at most K'H/C since M_uv≤H_v.
For this t, putting U=U_t, the second inequality of (1) follows
first with additional error H/L+K'H/C. This is independent of
the selections. Take L,C arbitrarily large for fixed K'. To
state the result with a single set U on each n, choose L and C
tending to infinity sufficiently slowly by a diagonal argument
on (4). One may similarly let A tend to infinity. A larger C
strengthens the conclusion for each fixed smaller threshold.

There is also a version with an a priori **fixed bound on
recipient exponents** once an arbitrarily small error is
specified. First fix L and C to make the two layer errors small.
The estimates (4) hold along every sequence E→∞, E≤J. Thus by
contradiction for each desired error fraction one may use a
sufficiently large fixed E for all large a, with that error
fraction in place of o(a). Every counted outgoing payment is
then to a vertex with e_v<E. This order of quantifiers does
not give a single fixed E for all error fractions.

## The second copy in the size inequality

Each odd edge counts once in H−log₂ Y. The F and P_J edges all
end inside U. They are disjoint from O(U), which pays B+F*+P_J
up to o(a). Consequently

    H ≥ log₂ Y + F+P_J + B+F*+P_J − o(a),

proving (2). More precisely one can use the entire odd weight
ending in U in place of F+P_J, since it too is disjoint from
O(U). The duplicate cost does not come from counting any edge
twice. The column bound alone already accounts for the first
copy. The return cut accounts for the second.

## Independent audit

I found no counterexample to ReturnCut18 under the stated
inputs. Its path decomposition must account for completion
of cut edges as well as ordinary sinks, since the total
length-weight after completion is bounded using both outgoing
terms. Each labelled withdrawal need only be filled once,
independently of the source of the path. This also handles a
cut taken inside a cycle. The different-order refinement at
2^s T^j+1 permits negative s by rational scaling, and the
all-a field bound applies since gcd(j,s)=gcd(j,b). The
zero-base restart applies to any fixed length, with an
independent odd source if the restart is at an odd base.

I reran the original script. It reproduced 33 real cuts and
762 total cases, including 236 residual circulations. Separately
I enumerated all 2,074 odd-vertex subsets across the five known
examples. The cut conservation identity and the lower bound
obtained by retaining both entering and internal edges held
within 10^(−8) bits in each numerical calculation. These tests
do not validate the external height inputs.
