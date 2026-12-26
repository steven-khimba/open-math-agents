# Bounding the height by charging payments to later chain ends

Use [Defect30](Defect30.md) for notation, the source of the chain
decomposition and the base-2 Artin density input. Write q=Ω(2^a+1),
c=1+1/0.53949, t=∛3. Under that density input,

    H ≪ (K+1)² (c t²)^K c^(−q),
    K ≥ (0.3891 − o(1)) log₂ H.

This bounds the binary exponent a as well. This argument does
not use abc or Vojta. The constant is not made effective.

## Counting ends and payments

Order the maximal odd chains and the singleton 2^a by increasing head x.
For each odd chain write y=p^e=1+2^h(x−1) for its end. The odd part
of the telescoped unitary equation is

    (2^a+1) ∏ (x+1)_odd = ∏ y

over odd chains. Thus each prime in an odd head payment x+1 belongs
to exactly one end. Let r count ends of exponent e≥2, and put
E=Σ_ends (e−1)≤K. In fact K sums the exponent excess and the
excess ν₂(X+1)−1 over all odd blocks X. Also

    b ≤ K−q+1+r.

Indeed Σ_heads (Ω(x+1)−2)≤K−q since the sum over all odd
blocks equals K−q and all terms are nonnegative. Every head
costing zero is 3 or 2p−1 with p an odd prime. The latter requires
an end p^e with e≥2 by maximality, and different such heads use
different ends.

Mark an odd chain if x+1 has an odd factor belonging to a later end.
For an end p^e let d be the number of copies of p paid by strictly
earlier odd heads, excluding the even singleton. Thus 0≤d≤e,
d=0 if e=1 (a previous head pays odd part strictly below p in
that case), and the number of marks is at most Σ d.

## Reduced denominators

For each prefix write its abundance as N/D in lowest terms, s=log₂ D.
As in Defect30, log₂ x ≤ s+log₂(4(b+1)). Every odd step has

    s' ≤ s + log₂ y − d log₂ p

since the earlier copies are still in N. If unmarked, all odd
payments of this head cancel against earlier or current ends.
For each such prime total payments through this step are at most
its full exponent in the corresponding end. At the current end
this also cancels all d earlier copies, even if p divides x+1.
Thus N'≤N·2^(h+ν₂(x+1))/p^d, and D'≤N' since abundance is ≥1.
Consequently

    s' ≤ s + h + ν₂(x+1) + 1 − d log₂ p          (unmarked).

Write s'≤Fs+O(K+1) in each step. For e=1 the Artin length
bound gives F=c for unmarked and 1+c for marked. For e≥2
elementary lifting gives

    h ≤ ν₂(p^e−1) ≤ log₂(p+1)+log₂ e,
    log₂ p ≤ (log₂ x + O(log(e+1)))/(e−1).

Indeed for even e one of p±1 has valuation one, and for odd e
use ν₂(p−1) directly. Thus take F=1+(e−d)/(e−1) for marked
steps and F=1+max(0,1−d)/(e−1) for unmarked steps. Here
ν₂(x+1) and e are at most K+1. The even singleton costs F=2 once.

## Multiplying the costs

Let m be 1 for a marked chain and 0 otherwise. We claim

    F t^(d−m) ≤ c                     (e=1),
    F t^(d−m) ≤ t^(2e−2)              (e≥2).

For e=1 use 1+c≤ct. For e=2 the unmarked costs at d=0,1,2
after weighting are 2, t, t². For marked steps they are 3/t, 2, t.
For e≥3 write j=e−d. Then (1+j/2)t^(−j)≤1.05 for j≥0
by checking j=0,1 and the successive ratios thereafter. Hence
F t^(d−m) ≤ 1.05 t^e ≤ t^(2e−2).

All original factors are ≥1. Their product dominates the product
for every subinterval, and Σ(d−m)≥0. Thus the product is at most

    2 c^(b−r) t^(2E) ≤ 2 c^(K−q+1) t^(2K).

Summing O(K+1) additive errors over b+1≤2K+2 steps bounds every
prefix s. Each actual log₂ y before cancellation is ≤c log₂ x+O(1)
by Defect30. This proves the claimed bound on H, and taking logs
gives the second assertion since 1/log₂(c t²)>0.3891.
The argument leaves K unbounded.

[Exact checks](payments31.py) and [output](payments31.log) cover
22,948 weighted inequalities through e=150, the five known examples,
and 14,280 local cancellations including multiple contributions
to one end. These check arithmetic, not the external density input.
