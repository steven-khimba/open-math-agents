# Distinct terminal powers increase the cost of sharing

Use the notation of [FactorialTransfer](FactorialTransfer.md).
For a unitary perfect n let a=ν₂(n)=km with k a power of two and
m odd, h=Ω(m), w=ω(m). Select at most one incoming payment at each
odd prime and follow selected arrows from 2. Q is the product of
unused odd payments from reached vertices and 2, including every
copy. W=m if m is a power of a single odd prime dividing 2^k+1
and W=1 otherwise. Let r count split odd primes (those with two or
more different suppliers). Logs are binary except for ln.

**Result.** With ε=1/100000, uniformly in the choices as h grows,

    log(WQ) ≥ [h+(1+ε)(h−r)_+−o(h)] log h.                       (1)

When every selected payment on the reached forest is a whole power,

    log(WQ) ≥ (2+ε−o(1)) h log h.                                (2)

In particular (2) applies to the two stopping conventions of
FactorialTransfer, including stopping at the first split prime.
For each fixed odd prime ℓ and a=ℓ^s, (1) gives Q≥s^((1−o(1))s)
even if a largest payment is selected at every odd prime. The old
coefficient was 2/3. Under the stopping conventions the earlier
coefficient 1 increases to 2+ε.

The same assertions hold with h replaced by 2^(w−1) and W by 1
as w grows. The inequalities impose no upper bound on Q. They
allow very large powers of shared primes, even at a single base.

## 1. Input from the separate groups

Take H=h or H=2^(w−1). Sections 2 and 4 of FactorialTransfer give
H−o(H) disjoint groups d with positive integers O_d,J_d and

    A_d = Λ_d 2^t_d O_d/J_d,   |Λ_d−1|≤2H^(−4),
    ∏ O_d ≤ WQ,      ∏ J_d < 2Q,     Σ(A_d−1)≤1.                 (3)

Here W is set to 1 in the second version. A_d is the abundance
∏(1+1/X) of the group, possibly empty. Each X is a full odd
power, and bases in different positions are distinct. O_d is the
product of the unused odd factors in the group including any
seed correction. J_d is the product of the extra incoming factors
I_X=X/(selected payment at X). The J_d are pairwise coprime.
The numbers O_d and J_d are odd. No group has J_d=1 and
2^t_d O_d/J_d=1 simultaneously. The exclusion of that case uses
[LongStem](LongStem.md) for even a and the short elementary
argument of FactorialTransfer for odd a.

Each vertex with selected children Y has

    X+1 = 2^b m_X ∏ (Y/I_Y),   b≥1,

with m_X odd and ∏ m_X dividing O_d. In particular at a terminal
X+1=2^b u with u dividing O_d. This is the terminal observation
in the [moving-root budget](../erdos1052-research/research/erdos1052/erdos1052-moving-charge-layer-budget.md),
used here also when extra inputs occur.

## 2. A terminal with a controlled exponent

Within one group write O,J for O_d,J_d. Choose one child of
each nonterminal, partitioning its vertices into disjoint paths
ending at distinct terminals. Going up one edge from Y to X,

    X≥2Y/I_Y−1,     X≥(3/2)Y/I_Y

since Y/I_Y≥3. A path ending at L therefore has reciprocal sum
at most 3J/L. At most log O terminals have u>1. The others have
the form 2^b−1 with distinct b. Consequently paths ending at
terminals greater than B≥1 contribute in total at most

    3J (log O+4)/B                                               (4)

to the reciprocal sum, by the geometric series. The same bound
holds for the log abundance in natural logs. For J=1 a slightly
enlarged bound controls the reciprocal sum of all vertices above B, including
those on paths ending at small terminals. Indeed positions above
B on such a path cost at most 3/B per path, and there are at most
log(B+1)+log O small terminals. Thus in this last use take
3(2 log O+log(B+1)+4)/B.

We may arrange g_d/log H→∞ uniformly in the initial selection,
where g_d is the scale from FactorialTransfer. Increase the scale
threshold there to at least (log H)√(log log H). For individual
prime powers this still discards O(1+log log H) indices per prime.
For H=h with w≥√h the chosen b is larger than any fixed power of
log H. For H=2^(w−1) the largest prime is ≫w log w by the elementary
prime counting bound. Thus the same H−o(H) groups satisfy
|Λ_d−1|≤2·2^(−g_d), smaller than every fixed negative power of H.

If log(WQ)>3H log H both asserted bounds follow immediately.
Otherwise fix 0<η<1. We show that only o(H) groups have O<H^(1−η).
Put R=2^t O/J. If R=1 then O=J>1, so at most H^(1−η) such groups
have O<H^(1−η), by coprimality.

Fix any constant K≥4. Discard J>H^K at a cost of at most
(3H+1)/K groups by (3). For R≠1, O<H and J≤H^K, we have
R=A/Λ≥1/2 for large H. Its reduced denominator is at most J
if t≥0, and at most 2^(−t)J≤2O otherwise. Hence |R−1|≥1/(2H^K).
Since A≤2 and the scale error is negligible, A−1≫H^(−K).
Equation (4) with B=H^(2K+3) supplies a terminal at most B,
since otherwise ln A≪H^K(log H+4)/B while ln A≥(A−1)/2.
For O<H^(1−η) this leaves O_K(H^(1−η) log H) possible pairs
(u,b) since u divides O. Each pair determines a distinct terminal
and can occur in at most one group. Thus the upper limit of the
exceptional proportion is at most 3/K for every K, proving the claim.

## 3. Whole groups

At most r groups have J>1, since each needs a distinct split
vertex. Groups with J=1 satisfy a stronger restriction. The
[shifted hyperbola argument](ShiftedTerminals.md) proves that
all but o(H) of them have O>H^(2+ε). This applies regardless
of the other groups and uses only the original threshold in (3).
Summing log O over the selected groups gives at least

    [(1−η)H + (1+ε+η)(H−r)_+ − o_η(H)] log H.

Let η decrease to zero for (1). When every J=1 the stronger
estimate applies throughout, proving (2).

## 4. A consequence for primes with many suppliers

Let M_q be the largest incoming power of q at any row, and let
G=∏_{odd q|n} X_q/M_q. Taking largest payments gives Q≤G.
Write D for Q under the different convention of stopping at
the first split odd prime. Each payment in D goes to a split q
and their product at q divides X_q. Hence

    D ≤ G² ∏_{split q} max(1,M_q²/X_q).

In particular, if no supplier provides more than half of the copies
at any split q, then log G ≥ (1+ε/2−o(1))H log H − (log W)/2.
The unrestricted bound (1) applies to G even with a dominant
supplier. Neither bound excludes large G or controls the size of
a when m has few prime factors.

## Verification

The [replay](check_terminal_cost.py) checks terminal and path
bounds in the five examples, with every reachable choice of arrows.
It also tests exact cancellation on 5,655 synthetic chain pairs
([results](terminal_cost.log)).
The [local Lean lemmas](TerminalCost.lean) check selected steps
([axioms](TerminalCost.log)). The asymptotic deductions and the
lattice count are written arguments.
