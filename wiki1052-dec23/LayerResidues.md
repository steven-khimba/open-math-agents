# A residue bound for all cyclotomic layers

Let n be unitary perfect and p an odd split prime with e=ν_p(n).
Follow payments from p through unsplit odd primes, stopping at
2 or any split prime. Let j count the copies of p received on
these first returns. Write H=(e−j) log p, with binary logs.
For every e=bc with c odd put

    G_d=(bd/rad(d)) log p,       r=τ(c),       W=H+1+2 log c,
    λ=276/167.

Then

    ∑_{d|c} log G_d ≤ (log λ)(H+1) + r log(128(1+W/r)).        (1)

In particular, for any odd prime ℓ and e=ℓ^J, uniformly in p,

    H ≥ (log ℓ)/(2 log λ) · J² − O(J log(J log ℓ)).

At p=ℓ=3 the required outside supply in copies of 3 is therefore

    e−j ≥ 0.689826… J² − O(J log J).

This improves the coefficient 1/2 in [BranchedReturns](BranchedReturns.md).
It also works for general pure prime powers, and does not assume
that any of the unsplit vertices have exponent one. The argument
combines [ReturnLayers](ReturnLayers.md) with the modular estimate
of [ResidueGrowth](ResidueGrowth.md). The new step is to stop the
recurrence before the cyclotomic approximation can change the
sign of an integer gap.

## The exact cut identities

Use the partition in ReturnLayers. Suppress d and write
F=Φ_(2d)(p^b), N=bφ(d), G=G_d. The initial payment assigned
to the group is Fγ/δ, with γ,δ odd positive integers and
∑ log(γδ)≤2 log c. The original group has m unsplit vertices
with increasing full powers X₁,…,X_m. Let h_i be the number of
copies paid back to p by vertex i. Put j_i=∑_{k≥i} h_k and
A_i=∏_{k≥i}(1+1/X_k). At the final empty suffix j_{m+1}=0
and A_{m+1}=1.

Let M_i be the product of payments out of the suffix other than
returns to p, including the initial payment from p to all
recipients outside the suffix. This is an integer. In fact every
unsplit vertex receives its entire power from its unique parent,
which is either p or a larger vertex. Therefore

    M_i p^j_i = A_i Fγ/δ,       M_{i+1}=M_i X_i/a_i,
    a_i=(X_i+1)/p^h_i.

Here a_i is even, since p is odd. The second equality replaces
the entire output a_i by the input X_i of the removed vertex.
Write M=M₁ and V=log(Mγδ). We have m≤log M, ∑ log M<H+1
and ∑ V<W. Also 1≤A_i<2, and the cyclotomic estimate of
ReturnLayers gives

    3/5 ≤ F/p^N,      |F/p^N−1|≤2·2^(−G).

Use a fixed scaling exponent s=max(0,j₁−N) in this group.
Since Mδ=γ A₁(F/p^N)p^(N−j₁)≥1 we have
s log p≤log γ+2. Set

    I_i=γ p^(s+N−j_i),       L_i=δ M_i p^s,       D_i=L_i−I_i,
    B_i=log I_i,             w_i=log(X_i+1)  (i≤m).

All three quantities I_i,L_i,D_i are integers. We have
B₁≤V+3 by the ratio L₁/I₁=A₁ F/p^N≥3/5 and the bound on s.
Every D_i is nonzero. For nonempty suffixes L_i is even and
I_i is odd. At the empty suffix equality would imply F=p^N,
impossible since F≡1 modulo p.

## Reaching the cyclotomic scale

If B_i<G−4, then D_i is positive since

    D_i/I_i = A_i F/p^N−1 ≥ −2·2^(−G)

and D_i is a nonzero integer. The empty suffix cannot have
B_i<G−4, since there |D_i|≤2·2^(B_i−G)<1. For a nonempty
suffix below this threshold use A_i−1≤2m/(X_i+1) to obtain

    D_i ≤ 2m·2^(B_i−w_i)+4·2^(B_i−G).

The last term is below 1/4. Thus with C=log(4(m+1)),

    w_i ≤ B_i+C−log D_i.                                    (2)

Suppose both i and i+1 are below the threshold. Write B=B_i,
y=h_i log p, α=log a_i. Then w_i=y+α, B_{i+1}=B+y and

    a_i D_{i+1}=D_i X_i−I_i.

If h_i>0, write s+N−j_i=k h_i+r₀ with 0≤r₀<h_i.
The [two modular multiples](ResidueGrowth.md#proof-of-2)
give D_{i+1}≥p^h_i/(16 a_i^k γ). In detail, the two positive
multiples of X_i are

    γ p^r₀ + a_i^(k+1) D_{i+1},
    γ + a_i^(k+2) p^(h_i−r₀) D_{i+1}.

If the first initial term is at most X_i/2, use the first
multiple and X_i≥a_i p^h_i/2. If γ>X_i/2, use D_{i+1}≥1.
Otherwise the second multiple suffices since the failure of
the first case implies a_i p^(h_i−r₀)<4γ.

From (2) we obtain w_{i+1}≤B+C+4+log γ+min(y,kα).
Put t=8/15 and P_i=B_i+t w_i. The [rate inequality](ResidueGrowth.lean)
applies because ky≤B and y≤B+C. It gives

    P_{i+1} ≤ λ P_i + 2(C+2)+t log γ.                         (3)

For h_i=0 the same bound follows directly from (2) and
B_{i+1}=B. Denote the additive error by E. We have
E≤3V+8 since C≤2+m and m≤V.

Take the first index l with B_l≥G−4. If l=1 then G≤V+7.
Otherwise P₁≤(1+t)(V+3)+t C≤3V+6. Iterating (3) gives

    P_{l−1} ≤ λ^(l−2)(3V+6+E/(λ−1)).

At the last step use B_l≤2 B_{l−1}+C by (2). In either
case, using l≤m+1 and λ−1>1/2, we obtain

    G≤128 λ^m (1+V).

Taking logarithms, summing and using concavity of log gives
(1). The logarithmic term is charged once per group. No
assumption about the signs of the gaps beyond the threshold
is used.

## Pure prime powers

Choose b=1 and c=ℓ^J. The left side of (1) is

    (J+1) log log p + J(J−1) log ℓ / 2.

If H≥J² log ℓ the stated estimate holds immediately. Otherwise
W/(J+1)=O(J log ℓ) and the last term of (1) is
O(J log(J log ℓ)). This proves the claim. It is an obstruction
to recycling almost all the valuation through unsplit trees.
It gives no upper bound for transfers between split primes.

The same substitution with e=bℓ^J, c=ℓ^J adds
(J+1) log b to the left side of (1). In particular the
quadratic lower bound still holds for any such multiple.

## Checks

The [Lean file](LayerResidues.lean) checks the sign test,
cut identity, constant comparison and recurrence induction.
The [earlier rate check](ResidueGrowth.lean) covers the
optimisation in (3). The cyclotomic assembly and summation
are written proofs. An in-memory extension of
[the small forest replay](check_return_layers.py) checked
37 steps below the threshold, including three positive-return
steps with both endpoints below it.
