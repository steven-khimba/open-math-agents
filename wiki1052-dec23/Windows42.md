# Overlap and exponent bounds inside a component

Let S be a strongly connected component of the odd payment graph
of a unitary perfect n, m its size, a=ν₂(n) and B=a+1+log(8m).
Use binary logs and order the blocks in S by increasing X_i=q_i^e_i.
Write H_i=log X_i. An upward edge i→j is an internal payment
with i<j. Its target has e_j≥2 since the payment is smaller than
X_i. Let s count distinct upward targets. Without abc,

    H_m ≪ B (2^(s+1)−1)^(m/(s+1)).                              (1)

The implied constant is absolute. For example s=1 gives base √3.
This is a different condition from [Return42](Return42.md#a-consequence-with-unrestricted-interacting-components)
since inputs from larger blocks may split arbitrarily.

## Overlap

Use the physical suffix products I,L of [Upward](Upward.md),
including all inputs from outside S and outputs to outside S.
Write D=L−I, J the part of X_i already supplied from outside
the suffix, T=X_i+1=A U with U going to the strict suffix,
and K=J A. With primes denoting the next step,

    I'=I U/J,     D T=I+D+K D',     1≤D≤2m I/T.

The last estimate follows from 1−I/L≤m/T and L/I<2.
With c=log(8m), b_i=log I_i+c and f_i=2b_i−b_{i+1}, we have

    f_i=b_i−log T+log K ≥ log D+log K+2,
    g_i=log gcd(I,U) ≤ f_i+f_{i+1}.

Indeed the gcd divides D+K D'. Only use g_i before the final
step. Set I_{m+1}=1. In particular b_{i+1}≤2b_i, b_1≤B by
[the component inventory](Feedback.md#inventory-and-deletion),
and H_i≤b_i.

Suppose s≥1. For i+s≤m put F=Σ_{j=0}^s 2^(s−j) f_{i+j}.
We claim F≥b_i−B. Assume F<b_i, since otherwise this is immediate.
Form s+1 vectors with coordinates the s upward targets. The first
records the logs of payments in I_i coming from earlier rows in S.
Its sum is at least b_i−B by the external budget. The remaining
vectors record U_i through U_{i+s−1}. The first such sum is
at least b_i−f_i. At offset 1≤j<s the sum is at least

    b_{i+j}−f_{i+j} ≥ 2^j b_i−F/2^(s−j) ≥ b_i.

At any coordinate the sum of the overlaps of each entry with
the cumulative previous entries covers the sum of all entries
except the largest. Indeed the uncovered increase at a step is
at most the increase in the running maximum. Each such overlap
is paid for by g at the corresponding step since earlier copies
still cross the cut whenever that target receives a new payment.
Choosing one maximum per coordinate leaves at least one of the
s+1 vectors fully covered. Hence

    b_i−B−f_i ≤ Σ_{j=0}^{s−1} g_{i+j} ≤ F−f_i.

This proves the claim and b_{i+s+1}≤(2^(s+1)−1)b_i+B.
Iterate with initial b₁≤B and use doubling on a remainder of
r<s+1 steps, where 2^r≤2(2^(s+1)−1)^(r/(s+1)). This gives
(1). For s=0 each suffix has I at most the outside budget in
product, so H_m≤B.

## A separate restriction on exponent intervals

Write λ_j=log q_j. Fix E≥2 and suppress the following intervals
on the log-height axis, counting overlaps just once:

    V = union over j with e_j>E of [log(E λ_j),log H_j].

For every fixed integer k≥2, put μ=max(E^(1/k),α), where α is
the positive root of Σ_{r=1}^{k−1} α^(−r)=1. Then

    log(H_m/B) ≤ m log μ + length(V) + O_k(1).                   (2)

In particular for all exponents ≤2 use k=2, E=2 to get base √2.
For all exponents ≤4 use k=3, E=4 to get the golden ratio.

To prove (2) put Z_i=B for H_i≤B. Above B put
Z_i=B·2^u where u is the length outside V from log B to log H_i.
Then Z_i is nondecreasing and Z_i/H_i nonincreasing. The suffix
bound gives H_j≤B plus the sum of H_i over earlier rows sending
to the suffix. Each such i pays a q_h with h≥j, hence H_i>λ_h,
so Z_j≤E Z_i by the suppression. If one such i≤j−k, we have
Z_j≤E Z_{j−k}. Otherwise multiply the suffix bound by Z_j/H_j
when H_j>B to obtain Z_j≤B+Σ_{r=1}^{k−1} Z_{j−r} for j>k.
For j≤k the initial doubling bound suffices.

For k≥3 add B/(k−2) to all Z's to remove the additive B in
the second recurrence while preserving the first inequality.
Induction gives Z_j≪_k B μ^j. For k=2 the additive B instead
costs a bounded geometric series on dividing by μ^j and taking
successive running maxima since μ≥√2. Restore the omitted length
to get (2). Both bounds weaken for many targets spanning many
exponent scales.
