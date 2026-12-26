# Many first payments to larger prime powers

Use binary logs. Let n be unitary perfect, m=ω(n) including 2,
and L=log log n. Order its full powers X_i=q_i^e_i by increasing
size. Write T_i=X_i+1 and H_i=log X_i. We call i→j a first
payment if i<j, q_j divides T_i and no earlier T_l is divisible
by q_j. We require both bases to be odd in the conclusions.

For any fixed ε>0 there is a constant δ>0 so that for all large
n there are at least

    (2L − (log 3 + ε)m) / log(15/8)                                (1)

first payments with **distinct suppliers and distinct recipients**,
each with log q_j≥δ H_i. This assumes rational abc for arbitrarily
small fixed losses. A negative lower bound imposes no condition.

Under the geometric inputs of [PrefixTorus](PrefixTorus.md) there
are constants c,δ>0 such that

    L ≥ ((log 3)/2 − c)m                                         (2)

forces at least c m such disjoint payments, again with log q_j≥δ H_i.
Thus the second assertion continues strictly past the threshold
where the first one stops giving a positive coefficient.

Each selected odd recipient has another supplier, since
q_j^e_j=X_j>X_i and the odd part of T_i is smaller than X_i.
The selected multiplicity is at most 1/δ. Unlike the matching
in [SpineMatching](SpineMatching.md), these edges are required to
go **upwards in full prime-power size**, and include the first
payment. The hypotheses here are more restrictive in terms of m.
Neither assertion rules out a matching or proves finiteness.

## A two-step estimate retaining the payments to earlier rows

Use the reduced suffix notation (2)–(4) of [PrimeLedger](PrimeLedger.md).
Take η>0 arbitrarily small and fixed in the abc input, increasing
C if necessary. Write

    r_i=log rad I_i,     V_i=b_i+r_i/2,       j_i=log J_i,
    S_i=∑ log q    over q|U_i with q not dividing I_i.

The primes counted in S_i each occur in a later row and never
contribute to S again. In fact for an odd prime q_j with j>i
the q_j-part of I_i consists of precisely the earlier payments,
since the total product of the T_l is 2n. It follows that its
appearance in S_i is equivalent to a first payment. In the case
of 2 there can be one exceptional introduction. We have
r₁=0, r'≤r+S and S≤log T≤b.

Apply abc to D T=I+(D+K D') as in (6) of PrimeLedger, now
allowing all labels. Charge the parenthesis in full. This gives

    (1−η)(d+log T) ≤ d+r+S+log A+1+max(d,k+d')+Z.

Cancel d from both sides after moving η(d+log T) to the right.
Only this error uses d+log T≤b. We obtain

    log T ≤ r+S+log A+1+max(d,k+d')+Z+ηb.

Substitute log T=b−f+k and k=log A+j to get

    (1−η)b ≤ f−j+r+S+1+max(d,k+d')+Z
            ≤ 2f+f'−j−k'+r+S.

Indeed d≤f−C+c₀ and k+d'≤f+f'−k'−C+c₀, with c₀=2 log(m+2).
The latter bound also covers d. The choice C≥c₀+Z+1 suffices.
Using 2f+f'=4b−b'' and r''≤r+S+S' gives

    V'' ≤ (3+η)V + 1.5 S + 0.5 S' − j − k'.                       (3)

The saving k' includes payments to earlier rows, even when
their recipients were already paid in other ways.

## Counting first payments of comparable size

For 0<δ<1 mark each i for which one of the primes counted in S_i
has log q≥δ b_i. Let N be the number of marked indices. Write
s_i=S_i/b_i. At an unmarked row s_i≤δ v_i, with v_i the number
of new primes at this step. Since ∑ v_i≤m, these costs sum to
at most δm. At marked indices s_i≤1.

For i≤m−2 put a₀=3+η. The unweighted bound immediately before
(3) also gives

    2S' ≤ b'+log T' = b''+k' ≤ a₀ V + S,

because S'≤log T'≤b'. Thus after dividing (3) by V we have

    log(V''/V) ≤ log a₀ + log(1+s_i/2) + log B_{i+1}
                 − k_{i+1}/(6 V_i),                              (4)

where B_{i+1}=5/4 if i+1 is marked and 1+s_{i+1}/3 otherwise.
Indeed if marked, the positive upper bound before deducting
the saving is at most (5/4)a₀+(7/4)s_i ≤ (5/4)a₀(1+s_i/2).
Otherwise S'/V≤2s_{i+1} by doubling, giving the other product
bound. In both cases the original positive upper bound
a₀+(1.5 S+0.5 S')/V is ≤6 for η≤1/2, so the derivative of
log₂ is at least 1/6 up to that bound. The two log costs per
marked row add to at most log((3/2)(5/4))=log(15/8). For an
unmarked row they add to at most 2s_i.

We have V₁=C and V_{i+1}≤1.5 b_{i+1}≤3b_i≤3V_i. At the top
V_m≥H_m≥(log n)/m. The exact telescoping identity is

    ∑_{i=1}^{m−2} log(V_{i+2}/V_i) = log((V_{m−1} V_m)/(V₁ V₂)).

Its right side is at least 2L−O(log m+log C). Hence

    2L ≤ m log(3+η) + N log(15/8) + 2δm + O_η(log(2m))
         − ∑_{i=1}^{m−2} k_{i+1}/(6 V_i).                          (5)

From the marked rows choose one prime each. They are distinct.
Remove at most two rows for the binary supplier and recipient.
Since b_i≥H_i this proves (1) on choosing η and δ sufficiently
small and then m sufficiently large. Here m→∞ follows from the
elementary doubling b'≤2b and V₁=C for each fixed η.

## At the boundary the loss cannot vanish

Suppose (2) fails for every c,δ. Choose a sequence with m→∞,
L/m≥(log 3)/2−o(1), and only o(m) disjoint first payments above
a relative threshold tending to zero. Choose η→0 and δ→0 slowly,
so δ is at least this threshold and C has log C=o(m).
For example choose successively smaller fixed η and then require
m large enough for each of the corresponding constants. More
precisely the endpoint cost in (5) is O(log m+log C). We can
also ensure C=2^o(m). By the selection argument N=o(m), so

    ∑ S_i/b_i = o(m),     ∑_{i=1}^{m−2} k_{i+1}/V_i = o(m).         (6)

In (3) the positive excess of log(V''/V) over log 3 sums to
o(m), by (4), since N=o(m). The signed sum of these differences is at least
−o(m) by the endpoint bounds. Thus

    ∑_{i=1}^{m−2} |log(V_{i+2}/V_i)−log 3| = o(m).                 (7)

Also r_i/V_i tends to zero on all but o(m) rows. To see it,
fix an even distance 2d. Discard the first 2d indices and the
2d-neighbourhoods of exceptions in (6) and (7), taking thresholds
tending to zero slowly. This costs o(m) indices. Elsewhere the V at distance
2d below is at most 2·3^(−d) V_i by (7). The intervening S
terms cost o(V_i) there by (6), because V_{l+1}≤3V_l and the
window has fixed length. Since r≤V and r'≤r+S, taking d large
proves convergence in proportion.

Consequently, on all but o(m) rows in the middle third and
on every fixed window around a suitably chosen one of them,

    r_i/b_i→0,      k_i/b_i→0,      S_i/b_i→0,
    b_{i+2}/b_i→3,  1.5−o(1) ≤ b_{i+1}/b_i ≤ 2.                   (8)

Indeed V_i/b_i→1, the bounds on consecutive ratios follow from
doubling and the two-step limit, and then the second sum in (6)
controls k_i/b_i. Use a growing window by choosing the rate of
growth sufficiently slowly. The scale b_i on such a central row
grows exponentially in m by telescoping (7) from the start on
either parity (V₁,V₂≥C). In particular C and log m are o(b_i).

## Positive expansion with no descendant trees

Fix the central row i along this sequence and take H=b_i. For
each fixed l≥0 the row i+l has log size comparable to H and

    log rad T_{i+l} ≤ log A_{i+l} + r_{i+l} + S_{i+l} = o(H).

Moreover (4) of PrimeLedger gives H_j≥(0.5−o(1))b_j at every
such j. In particular the relative heights H_{i+l}/H tend to
infinity as l increases after passing to limits, since every
two steps triple b. Work along one nonprincipal ultrafilter
with the notation of PrefixTorus. The suffix ratio P=L_i/I_i
has height O(H), rate zero and denominator radical of log o(H).

For every fixed integer l>0 set

    F_l = ∏_{i≤j<i+l} (1−1/T_j)^(−1).

It belongs to k(U) since T_j∈U. The omitted suffix gives
0<P/F_l−1≤2m · 2^(−H_{i+l}) eventually. By fact 1 of PrefixTorus
P is algebraic over k(U), since the saving in the exponent is
arbitrarily large for fixed choices of l. By fact 2 it is a
finite sum of elements of U.

Let x=lim H_i/H>0. Choose a positive integer d such that −dx
is absent from the finite list of rates of that sum. Fix l so
that lim H_{i+l}/H>dx, and expand each reciprocal in F_l through
degree d using its geometric series. The error has rate at most
−(d+1)x by the ordering. The resulting finite positive sum of
U-elements has a term T_i^(−d) of rate −dx. Its difference
from P has rate strictly below −dx. This violates rate separation
in fact 3 of PrefixTorus since all the terms of rate −dx have
one sign. This proves (2) subject to the geometric inputs.

The last step needs no argument about infinite chains. The new
obstruction outside this range is that the sum of the savings
k_{i+1}/V_i can be of order m, and then shifts need not have
small radical on typical windows.

## A concrete consequence and check scope

If m≤1.10 log₂ a for a=ν₂(n) sufficiently large, then m≤1.10 L.
Thus more than one quarter of all rows must supply distinct
larger full powers as in (1). Indeed

    20/11 − log₂ 3 − 0.005 > (log₂(15/8))/4.

Pick ε=0.005. This statement needs only rational abc. The same
holds if one assumes m≤1.10 L directly. The arguments above
require no assertion of existence in this range.

[Five local Lean checks](UpwardMatching.lean) cover (3)'s underlying
two-step inequality, the bound for S', both price comparisons in
(4) and the product 15/8 ([axioms](UpwardMatching.log)). They
do not establish the analytic or geometric inputs.
