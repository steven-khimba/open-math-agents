# A lower bound on outside supply at every split odd prime

Use binary logs. Let p be any odd prime of exponent e in a unitary perfect n. Assume it has at least two distinct suppliers. Starting at p follow the odd factors of each successor X+1 until reaching any split prime, including p itself. Here X is the full power of a base in n. Count j copies of p received on these first returns, with multiplicity. Put H=(e−j) log p. This measures the supply reaching p from 2 or other split primes through paths whose interiors are unsplit. All internal vertices have unique parents and decrease in full power, so these paths are unambiguous.

For **every** e=bc with c odd,

    4(H+1+2 log c) ≥ ∑_{d|c} log((bd/rad(d)) log p).              (1)

Writing u for the odd part of e gives the uniform consequence

    H ≥ τ(u) log(e log p) / (288 (1+ω(u))).                       (2)

In particular for a fixed odd prime ℓ and e=ℓ^k, outside supply costs order at least k² log ℓ bits. The [earlier recurrence](ReturnRecurrence.md) gives a logarithmic cost for simple returns alone. The bound here includes arbitrarily high powers at unsplit vertices. In the single split 5 branch H is exactly log D in [DivisorBudget](DivisorBudget.md). No abc input is used.

## Why the groups do not overlap

The [new search](spacing_search.json) found 363 different declarations with proved or solved labels, with 207 identified problem IDs. The [disjoint-set pigeonhole lemma from #74](https://wiki.lefttosolve.com/api/decl/198697) suggests giving each group its own set of available objects. The [exceptional divisor lemma from #479](https://wiki.lefttosolve.com/api/decl/2783770) identifies a hazard in doing so. We use a weighted version of disjoint counting and explicitly relocate repeated copies as in [LayerDensity](LayerDensity.md). These are adaptations, not applications of the full results of either problem.

Put B=p^b and F_d=Φ_(2d)(B). For every odd q dividing B^c+1, place its entire payment in group i=ord_q(B)/2. Put the full binary payment in group 1. The corrected products are F_d γ_d/δ_d, in lowest relative terms. The factors γ,δ are odd and

    ∑ log(γ_d δ_d) ≤ 2 log c.

Indeed q divides B^t+1 for t|c precisely for i|t, when its valuation is v_q(B^i+1)+v_q(t/i). Möbius inversion therefore moves one copy from each i q^k|c, k≥1, back to i. The binary valuation is constant on odd t. Each unsplit recipient now belongs to just one group, together with all its unsplit descendants up to the stopping rule.

Suppress d. Write m for the number of internal vertices in that group and A for their product of (1+1/X). Write M for the product of all outgoing payments to 2 or to split primes other than p, including direct payments from p in this group. Let j_d be the group return exponent. Cancellation gives

    A F γ/δ = M p^j_d,       1 ≤ A < 2,      M ≥ 2^m.

Across groups ∏M = p^(e−j)(1+p^(−e)) ∏A < 2^(H+1) by the full abundance identity, since 2 is omitted. Also ∏M≥2 from the binary payment of p, so H>0 and H≥log 3.

## A cost for every group

Put N=bφ(d), g=bd/rad(d), G=g log p. The Möbius product for F/p^N consists of (1+p^(−gt)) with exponents ±1 for t|rad(d). For z=p^(−g)≤1/3, both the product and its inverse are bounded above by exp(z/(1−z²))≤1+2z. The latter follows from exp(v)≤1/(1−v) and z≤1/3. Hence

    R=M δ p^(j_d−N)/γ = A F/p^N,      |A−R| ≤ 4·2^(−G).

Set K=Mγδ, W=log K. We have W≥m and W≥1. Otherwise m=0 and F=1, impossible since the Möbius formula gives F≥3/(1+2/3)>1. The reduced denominator of R is ≤3K. When j_d≥N it divides γ, and otherwise use R≥3/5 and numerator at most Mδ.

Order the internal powers X₁,…,X_m increasingly. Every prefix abundance P_i differs from R. For i<m its dyadic valuation is strictly smaller than v₂(M), because every omitted row pays a factor 2 and X is odd. At i=m equality would require F=p^N, impossible modulo p. This last distinction also covers the empty group.

Let S_i be the sum of the first i log X values. Clearing denominators and bounding the remaining abundance by telescoping gives

    1/(3K·2^S_i) ≤ |P_i−R| ≤ 2m/X_(i+1) + 4·2^(−G),

where the first term on the right vanishes at i=m. Consequently min(log X_(i+1),G) ≤ S_i+L with L=log(24(m+1)K). Until the next log X reaches G, we have S_(i+1)≤2S_i+L. At that crossing or at the final prefix this gives G≤2^m L. Since L≤5+2W and W≥1, log G≤W+log(5+2W)≤4W. Summing proves (1).

## Choosing a partition

Taking c=1 gives log(e log p)≤4(H+1), so the left of (1) is at most 36(H+1)≤72H. Among the 1+ω(u) factors consisting of the binary part of e and the exact odd prime powers in e, take a largest factor. If binary, take b to be the binary part. Otherwise include in b the binary part and the chosen odd prime to half its exponent rounded up. Then τ(c)≥τ(u)/2 and log b≥log e/(2(1+ω(u))). Each summand in (1) is at least log(b log p), proving (2).

The proof gives no upper bound for transfers between different split primes or from the binary row. It does not imply a bound on a=v₂(n).

[Lean](ReturnLayers.lean) checks the prefix recurrence and parity obstruction locally ([axioms](ReturnLayers.log)). [Exact controls](check_return_layers.py) exercise small corrected products and depth-one forests, including returns ([output](return_layers.log)). The full proof is written.
